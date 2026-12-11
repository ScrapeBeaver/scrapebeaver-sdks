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
# How long `resolve(wait=True)` reads the links again before it answers with what is there.
RESOLVE_WAIT_TIMEOUT = 200.0
RESOLVE_POLL_DEFAULT = 5.0
# An LLM call held for `wait_seconds` gets that much on top of this per attempt.
LLM_TIMEOUT_MARGIN = 30.0
LLM_CREATE_WAIT_MAX = 90  # the longest `wait_seconds` of a create
LLM_GET_WAIT_MAX = 30  # and of a read
LLM_ASK_TIMEOUT = 300.0  # a waited-for task's own deadline is 5 minutes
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


# The LLM API's 429 codes, by the names the search API gives the same limits.
LIMIT_OF_CODE = {"rate_limited": "rate", "concurrency_limited": "concurrency"}


def api_error(body: Any) -> dict[str, Any]:
    """The LLM API's error object (`{"error": {code, message, retryable, request_id}}`), or {}."""
    inner = body.get("error") if isinstance(body, dict) else None
    return inner if isinstance(inner, dict) else {}


def limit_of(body: Any) -> str | None:
    """Which limit a 429 is about: `concurrency`, `rate` or `monthly`, in either API's way of saying it."""
    if isinstance(body, dict) and isinstance(body.get("limit"), str):
        return body["limit"]
    return LIMIT_OF_CODE.get(api_error(body).get("code", ""))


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
        if limit_of(body) in ("concurrency", "rate"):
            retry_after = body.get("retry_after") if isinstance(body, dict) else None
            after = _seconds(retry_after) or _seconds(response.headers.get("Retry-After"))
            return min(after if after is not None else _backoff(attempt), LIMIT_WAIT_MAX)
        return None
    if status == 409 and (attempt > 0 or api_error(_json(response)).get("code") == "idempotency_in_progress"):
        # The first request under the same request_id or Idempotency-Key is still running.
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
    said = api_error(body)
    text = detail if isinstance(detail, str) else said.get("message") or response.reason_phrase or "error"
    message = f"{status} {text}"
    common: dict[str, Any] = {"status": status, "body": body, "request_id": call.request_id or said.get("request_id")}

    if status in (401, 403):
        return errors.AuthenticationError(message, **common)
    if status == 402:
        return errors.InsufficientCreditsError(message, **common)
    if status == 429:
        return errors.RateLimitError(message, retry_after=_seconds(response.headers.get("Retry-After")), **common)
    if status == 409:
        return errors.ConflictError(message, **common)
    if status in (400, 404, 422):
        if status == 422 and isinstance(detail, list):
            message = "422 invalid request: " + "; ".join(
                f"{'.'.join(str(p) for p in d.get('loc', [])[1:])}: {d.get('msg')}"
                for d in detail if isinstance(d, dict)
            )
        elif said.get("details"):
            message += ": " + "; ".join(
                f"{d.get('field')}: {d.get('message')}" for d in said["details"] if isinstance(d, dict)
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
