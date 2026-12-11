"""Each API call, described once. Both clients send these; their methods only add the signature."""

from __future__ import annotations

import uuid
from collections.abc import Mapping, Sequence
from datetime import date, datetime
from typing import Any, Literal
from urllib.parse import quote

from . import models as m
from ._core import LLM_TIMEOUT_MARGIN, Call, compact, search_call, when

Device = Literal["desktop", "mobile", "iphone", "ipad"]
Safe = Literal["off", "moderate", "strict"]
TimeRange = Literal["day", "week", "month", "year"]
JsonFormat = Literal["json", "both"]


def search(
    *, html: bool, query: str | None, url: str | None, country: str | None, locale: str | None,
    device: Device | None, safe: Safe | None, time_range: TimeRange | None, uule: str | None,
    num: int | None, start: int | None, pages: int | None, ai_overview: bool | None,
    format: JsonFormat, max_attempts: int | None, request_id: str | None,
    extra_body: Mapping[str, Any] | None, timeout: float | None,
) -> Call[m.LightSearchResponse]:
    if (query is None) == (url is None):
        raise ValueError("pass a query or a url, not both")
    body = compact(
        {
            "query": query, "url": url, "country": country, "locale": locale, "device": device,
            "safe": safe, "time_range": time_range, "uule": uule, "num": num, "start": start,
            "pages": pages, "ai_overview": ai_overview,
            "format": None if html or format == "json" else format,
            "max_attempts": max_attempts, "request_id": request_id,
        },
        extra_body,
    )
    return search_call("/v1/search/light", m.LightSearchResponse, body, html=html, timeout=timeout)


def tab(
    path: str, model: type[Any], *, html: bool, query: str, country: str | None,
    locale: str | None, time_range: TimeRange | None, safe: Safe | None, start: int | None,
    format: JsonFormat, max_attempts: int | None, request_id: str | None,
    extra_body: Mapping[str, Any] | None, timeout: float | None,
) -> Call[Any]:
    body = compact(
        {
            "query": query, "country": country, "locale": locale, "time_range": time_range,
            "safe": safe, "start": start, "format": None if html or format == "json" else format,
            "max_attempts": max_attempts, "request_id": request_id,
        },
        extra_body,
    )
    return search_call(path, model, body, html=html, timeout=timeout)


def ai_overview(
    *, query: str, country: str | None, locale: str | None, uule: str | None,
    max_attempts: int | None, request_id: str | None, extra_body: Mapping[str, Any] | None,
    timeout: float | None,
) -> Call[m.AiOverviewSearchResponse]:
    body = compact(
        {"query": query, "country": country, "locale": locale, "uule": uule,
         "max_attempts": max_attempts, "request_id": request_id},
        extra_body,
    )
    return search_call(
        "/v1/search/ai-overview", m.AiOverviewSearchResponse, body, html=False, timeout=timeout
    )


def search_id(search: str | Any) -> str:
    if isinstance(search, str):
        return search
    meta = getattr(search, "search_metadata", None)
    if meta is None or not getattr(meta, "id", None):
        raise ValueError("pass a search's id or the search response itself")
    return meta.id


def resolve(*, search: str | Any, links: Sequence[str] | None) -> Call[m.ResolveResponse]:
    """Queue the links; the API answers at once with what is resolved so far."""
    body = compact({"id": search_id(search), "links": list(links) if links else None})
    return Call("POST", "/v1/resolve", m.ResolveResponse, json=body)


def resolved(*, search: str | Any) -> Call[m.ResolveResponse]:
    return Call("GET", f"/v1/resolve/{quote(search_id(search), safe='')}", m.ResolveResponse)


def usage(
    *, since: str | None, from_: str | date | datetime | None, to: str | date | datetime | None
) -> Call[m.UsageResponse]:
    params = compact({"since": since, "from": when(from_), "to": when(to)})
    return Call("GET", "/v1/search/usage", m.UsageResponse, params=params)


def usage_export(
    *, since: str | None, from_: str | date | datetime | None, to: str | date | datetime | None,
    cursor: str | None, limit: int | None, order: Literal["asc", "desc"] | None,
) -> Call[m.ExportResponse]:
    params = compact(
        {"format": "json", "since": since, "from": when(from_), "to": when(to),
         "cursor": cursor, "limit": limit, "order": order}
    )
    return Call("GET", "/v1/search/usage/export", m.ExportResponse, params=params)


def limits() -> Call[m.ClientLimitsResponse]:
    return Call("GET", "/v1/search/limits", m.ClientLimitsResponse)


# LLM answers (/v1/llm)

LlmStatus = Literal["queued", "running", "completed", "failed", "expired", "cancelled"]
# Statuses a usage export filters by: a task's, or `in_progress` for queued and running.
LlmExportStatus = Literal["queued", "running", "completed", "failed", "expired", "cancelled", "in_progress"]


def _engine(engine: str) -> str:
    if not engine:
        raise ValueError("pass an engine, e.g. \"chatgpt\"; client.llm.engines() lists them")
    return quote(engine, safe="")


def llm_create(
    *, engine: str, prompt: str, tag: str | None, wait_seconds: int | None, deadline_seconds: int | None,
    idempotency_key: str | None, extra_body: Mapping[str, Any] | None, timeout: float | None,
) -> Call[m.LlmTask]:
    body = compact(
        {"prompt": prompt, "tag": tag, "wait_seconds": wait_seconds, "deadline_seconds": deadline_seconds},
        extra_body,
    )
    key = idempotency_key or str(uuid.uuid4())
    # The call is held for `wait_seconds`: the timeout of each attempt is that and the usual margin.
    held = (wait_seconds or 0) + LLM_TIMEOUT_MARGIN
    return Call(
        "POST", f"/v1/llm/{_engine(engine)}/tasks", m.LlmTask, json=body, timeout=timeout or held,
        request_id=key, headers={"Idempotency-Key": key},
    )


def llm_bulk(
    *, engine: str, prompts: Sequence[str | Mapping[str, Any]], deadline_seconds: int | None,
    extra_body: Mapping[str, Any] | None, timeout: float | None,
) -> Call[m.LlmBulkResponse]:
    items = []
    for prompt in prompts:
        item = {"prompt": prompt} if isinstance(prompt, str) else dict(prompt)
        # Each item its own key, so that a retry of the whole call creates and charges nothing twice.
        item.setdefault("idempotency_key", str(uuid.uuid4()))
        items.append(item)
    body = compact({"items": items, "deadline_seconds": deadline_seconds}, extra_body)
    return Call("POST", f"/v1/llm/{_engine(engine)}/tasks/bulk", m.LlmBulkResponse, json=body, timeout=timeout)


def llm_get(*, task_id: str, wait_seconds: int | None) -> Call[m.LlmTask]:
    return Call(
        "GET", f"/v1/llm/tasks/{quote(task_id, safe='')}", m.LlmTask,
        params=compact({"wait_seconds": wait_seconds}), timeout=(wait_seconds or 0) + LLM_TIMEOUT_MARGIN,
    )


def llm_cancel(*, task_id: str) -> Call[m.LlmTask]:
    return Call("POST", f"/v1/llm/tasks/{quote(task_id, safe='')}/cancel", m.LlmTask)


def llm_tasks(
    *, engine: str | None, status: LlmStatus | None, tag: str | None, since: str | date | datetime | None,
    cursor: str | None, limit: int | None,
) -> Call[m.LlmTaskPage]:
    params = compact(
        {"engine": engine, "status": status, "tag": tag, "since": when(since), "cursor": cursor, "limit": limit}
    )
    return Call("GET", "/v1/llm/tasks", m.LlmTaskPage, params=params)


def llm_engines() -> Call[m.LlmEngineList]:
    return Call("GET", "/v1/llm/engines", m.LlmEngineList)


def llm_usage(
    *, since: str | None, from_: str | date | datetime | None, to: str | date | datetime | None
) -> Call[m.LlmUsageResponse]:
    params = compact({"since": since, "from": when(from_), "to": when(to)})
    return Call("GET", "/v1/llm/usage", m.LlmUsageResponse, params=params)


def llm_usage_export(
    *, since: str | None, from_: str | date | datetime | None, to: str | date | datetime | None,
    status: Sequence[LlmExportStatus] | None, cursor: str | None, limit: int | None,
    order: Literal["asc", "desc"] | None,
) -> Call[m.LlmUsageExport]:
    params = compact(
        {"format": "json", "since": since, "from": when(from_), "to": when(to),
         "status": list(status) if status else None, "cursor": cursor, "limit": limit, "order": order}
    )
    return Call("GET", "/v1/llm/usage/export", m.LlmUsageExport, params=params)


def llm_limits() -> Call[m.LlmLimitsResponse]:
    return Call("GET", "/v1/llm/limits", m.LlmLimitsResponse)


# Account (/v1/account): the credits every product spends


def balance() -> Call[m.BalanceResponse]:
    return Call("GET", "/v1/account/balance", m.BalanceResponse)


def ledger(
    *, product: str | None, since: str | date | datetime | None, cursor: str | None, limit: int | None
) -> Call[m.LedgerResponse]:
    params = compact({"product": product, "since": when(since), "cursor": cursor, "limit": limit})
    return Call("GET", "/v1/account/ledger", m.LedgerResponse, params=params)
