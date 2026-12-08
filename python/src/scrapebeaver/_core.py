"""What the sync and async clients share: settings, how a call is described, retries and errors."""

from __future__ import annotations

import os
import random
import uuid
import warnings
from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Any, Generic, TypeVar

import httpx
from pydantic import BaseModel, ValidationError

from . import _errors as errors
from ._version import __version__

DEFAULT_BASE_URL = "https://api.scrapebeaver.com"
DEFAULT_TIMEOUT = 90.0
RESOLVE_WAIT_TIMEOUT = 200.0
DEFAULT_MAX_RETRIES = 2
KEY_VARIABLES = ("SCRAPEBEAVER_API_KEY", "SCRAPEBEAVER_KEY")

BACKOFF_BASE = 0.5
BACKOFF_MAX = 8.0
UNAVAILABLE_WAIT_MAX = 30.0
LIMIT_WAIT_MAX = 60.0

M = TypeVar("M", bound=BaseModel)


@dataclass(frozen=True)
class HtmlPage:
    """Google's page itself, for the `*_html` methods (`format: "html"`)."""

    html: str
    search_id: str | None
    verdict: str | None


@dataclass
class Call(Generic[M]):
    """One API call, described once and sent by either client."""

    method: str
    path: str
    model: type[M] | None
    json: dict[str, Any] | None = None
    params: dict[str, Any] | None = None
    timeout: float | None = None
    request_id: str | None = None
    html: bool = False
    headers: dict[str, str] = field(default_factory=dict)


def api_key(given: str | None) -> str:
    key = given or next((os.environ[v] for v in KEY_VARIABLES if os.environ.get(v)), None)
    if not key:
        raise errors.AuthenticationError(
            "No API key. Pass api_key=... or set SCRAPEBEAVER_API_KEY. "
            "Create a key at https://scrapebeaver.com/account"
        )
    return key


def base_url(given: str | None) -> str:
    return (given or os.environ.get("SCRAPEBEAVER_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")


def default_headers(key: str) -> dict[str, str]:
    return {
        "X-API-Key": key,
        "User-Agent": f"scrapebeaver-python/{__version__}",
        "Accept": "application/json",
    }


def compact(values: Mapping[str, Any], extra: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """The body or query: what the caller set, by the API's names, plus anything passed through."""
    out = {k: v for k, v in values.items() if v is not None}
    if extra:
        out.update(extra)
    return out


def when(value: str | date | datetime | None) -> str | None:
    if value is None or isinstance(value, str):
        return value
    return value.isoformat()


def search_call(
    path: str, model: type[M], body: dict[str, Any], *, html: bool, timeout: float | None
) -> Call[M]:
    body = dict(body)
    if html:
        body["format"] = "html"
    body.setdefault("request_id", str(uuid.uuid4()))
    return Call("POST", path, None if html else model, json=body, timeout=timeout,
                request_id=body["request_id"], html=html)


def _seconds(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _backoff(attempt: int) -> float:
    return min(BACKOFF_MAX, BACKOFF_BASE * 2**attempt) * (0.5 + random.random() / 2)


def retry_wait(attempt: int, response: httpx.Response | None) -> float | None:
    """Seconds to wait before attempt `attempt + 1`, or None when the outcome is final.

    `response` is None when the attempt failed without an answer (connection error, timeout).
    """
    if response is None:
        return _backoff(attempt)
    status = response.status_code
    if status == 503:
        after = _seconds(response.headers.get("Retry-After"))
        return None if after is None else min(after, UNAVAILABLE_WAIT_MAX)
    if status == 429:
        body = _json(response)
        if isinstance(body, dict) and body.get("limit") in ("concurrency", "rate"):
            after = _seconds(body.get("retry_after")) or _seconds(response.headers.get("Retry-After"))
            return min(after if after is not None else _backoff(attempt), LIMIT_WAIT_MAX)
        return None
    if status == 409 and attempt > 0:
        # A retry of ours found the first attempt still running under the same request_id.
        return _backoff(attempt)
    return None


def _json(response: httpx.Response) -> Any:
    try:
        return response.json()
    except ValueError:
        return None


def parse(model: type[M], data: Any) -> M:
    try:
        return model.model_validate(data)
    except ValidationError as e:
        warnings.warn(
            f"ScrapeBeaver answered a {model.__name__} this SDK version does not fully know "
            f"({e.error_count()} field(s) differ); returned unchecked. Upgrading the SDK fixes it.",
            stacklevel=4,
        )
        return model.model_construct(**data) if isinstance(data, dict) else model.model_construct()


def result(call: Call[M], response: httpx.Response) -> M | HtmlPage:
    """The call's answer, or the error it means."""
    if response.is_success:
        if call.html:
            return HtmlPage(
                html=response.text,
                search_id=response.headers.get("X-Search-Id"),
                verdict=response.headers.get("X-Verdict"),
            )
        assert call.model is not None
        return parse(call.model, response.json())
    raise error(call, response)


def error(call: Call[Any], response: httpx.Response) -> errors.ScrapeBeaverError:
    status = response.status_code
    body = _json(response)
    detail = body.get("detail") if isinstance(body, dict) else None
    text = detail if isinstance(detail, str) else response.reason_phrase or "error"
    message = f"{status} {text}"
    common: dict[str, Any] = {"status": status, "body": body, "request_id": call.request_id}

    if status in (401, 403):
        return errors.AuthenticationError(message, **common)
    if status == 402:
        return errors.InsufficientCreditsError(message, **common)
    if status == 429:
        return errors.RateLimitError(message, **common)
    if status == 409:
        return errors.ConflictError(message, **common)
    if status in (400, 404, 422):
        if status == 422 and isinstance(detail, list):
            message = "422 invalid request: " + "; ".join(
                f"{'.'.join(str(p) for p in d.get('loc', [])[1:])}: {d.get('msg')}"
                for d in detail if isinstance(d, dict)
            )
        return errors.InvalidRequestError(message, **common)
    if status == 502:
        response_model = None
        if call.model is not None and isinstance(body, dict):
            response_model = parse(call.model, body)
        verdict = body.get("search_metadata", {}).get("verdict") if isinstance(body, dict) else None
        return errors.SearchFailedError(
            f"502 Google did not return the page ({verdict or 'no verdict'}); not billed",
            response=response_model, **common,
        )
    if status == 503:
        return errors.ServiceUnavailableError(
            message, retry_after=_seconds(response.headers.get("Retry-After")), **common
        )
    return errors.ScrapeBeaverError(message, **common)


def connection_error(call: Call[Any], exc: Exception) -> errors.APIConnectionError:
    if isinstance(exc, httpx.TimeoutException):
        return errors.APITimeoutError(f"no answer in time: {exc}", request_id=call.request_id)
    return errors.APIConnectionError(f"could not reach the API: {exc}", request_id=call.request_id)
