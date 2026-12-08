"""Each API call, described once. Both clients send these; their methods only add the signature."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import date, datetime
from typing import Any, Literal

from . import models as m
from ._core import RESOLVE_WAIT_TIMEOUT, Call, compact, search_call, when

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


def resolve(
    *, search: str | Any, links: Sequence[str] | None, wait: bool, timeout: float | None
) -> Call[m.ResolveResponse]:
    body = compact({"id": search_id(search), "links": list(links) if links else None, "wait": wait})
    return Call(
        "POST", "/v1/resolve", m.ResolveResponse, json=body,
        timeout=timeout or (RESOLVE_WAIT_TIMEOUT if wait else None),
    )


def usage(
    *, since: str | None, from_: str | date | datetime | None, to: str | date | datetime | None
) -> Call[m.UsageResponse]:
    params = compact({"since": since, "from": when(from_), "to": when(to)})
    return Call("GET", "/v1/usage", m.UsageResponse, params=params)


def usage_export(
    *, since: str | None, from_: str | date | datetime | None, to: str | date | datetime | None,
    cursor: str | None, limit: int | None, order: Literal["asc", "desc"] | None,
) -> Call[m.ExportResponse]:
    params = compact(
        {"format": "json", "since": since, "from": when(from_), "to": when(to),
         "cursor": cursor, "limit": limit, "order": order}
    )
    return Call("GET", "/v1/usage/export", m.ExportResponse, params=params)


def limits() -> Call[m.ClientLimitsResponse]:
    return Call("GET", "/v1/limits", m.ClientLimitsResponse)
