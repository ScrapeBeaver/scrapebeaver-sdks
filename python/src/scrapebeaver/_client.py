from __future__ import annotations

import asyncio
import time
from collections.abc import AsyncIterator, Iterator, Mapping, Sequence
from datetime import date, datetime
from typing import Any, Literal, TypeVar

import httpx

from . import _calls as calls
from . import models as m
from ._calls import Device, JsonFormat, Safe, TimeRange
from ._core import (
    DEFAULT_MAX_RETRIES,
    DEFAULT_TIMEOUT,
    Call,
    HtmlPage,
    api_key,
    base_url,
    connection_error,
    default_headers,
    result,
    retry_wait,
)

T = TypeVar("T")
When = str | date | datetime | None


class _Settings:
    def __init__(
        self,
        api_key_: str | None,
        base_url_: str | None,
        timeout: float,
        max_retries: int,
    ) -> None:
        self.api_key = api_key(api_key_)
        self.base_url = base_url(base_url_)
        self.timeout = timeout
        self.max_retries = max_retries

    def request(self, client: httpx.Client | httpx.AsyncClient, call: Call[Any]) -> httpx.Request:
        return client.build_request(
            call.method,
            self.base_url + call.path,
            json=call.json,
            params=call.params,
            headers={**default_headers(self.api_key), **call.headers},
            timeout=call.timeout or self.timeout,
        )


class ScrapeBeaver:
    """The ScrapeBeaver API.

    >>> client = ScrapeBeaver()  # reads SCRAPEBEAVER_API_KEY
    >>> page = client.search("coffee shops london", country="GB")
    >>> page.organic_results[0].link
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: httpx.Client | None = None,
    ) -> None:
        self._settings = _Settings(api_key, base_url, timeout, max_retries)
        self._http = http_client or httpx.Client()
        self._owns_http = http_client is None

    def __enter__(self) -> ScrapeBeaver:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def close(self) -> None:
        if self._owns_http:
            self._http.close()

    def _run(self, call: Call[Any]) -> Any:
        attempt = 0
        while True:
            try:
                response = self._http.send(self._settings.request(self._http, call))
            except httpx.TransportError as exc:
                if attempt >= self._settings.max_retries:
                    raise connection_error(call, exc) from exc
                time.sleep(retry_wait(attempt, None) or 0)
                attempt += 1
                continue
            wait = None if attempt >= self._settings.max_retries else retry_wait(attempt, response)
            if response.is_success or wait is None:
                return result(call, response)
            time.sleep(wait)
            attempt += 1

    # Google Search

    def search(
        self, query: str | None = None, *, url: str | None = None, country: str | None = None,
        locale: str | None = None, device: Device | None = None, safe: Safe | None = None,
        time_range: TimeRange | None = None, uule: str | None = None, num: int | None = None,
        start: int | None = None, pages: int | None = None, ai_overview: bool | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.LightSearchResponse:
        """Google's results for a query (or your own Google results `url`). Billed when it answers.

        Check `organic_success` first; results are in `organic_results`, page 2 is
        `start=response.pagination.next_start`. `pages=N` returns pages 1..N in one call.
        """
        return self._run(calls.search(
            html=False, query=query, url=url, country=country, locale=locale, device=device,
            safe=safe, time_range=time_range, uule=uule, num=num, start=start, pages=pages,
            ai_overview=ai_overview, format=format, max_attempts=max_attempts,
            request_id=request_id, extra_body=extra_body, timeout=timeout,
        ))

    def search_html(
        self, query: str | None = None, *, url: str | None = None, country: str | None = None,
        locale: str | None = None, device: Device | None = None, safe: Safe | None = None,
        time_range: TimeRange | None = None, uule: str | None = None, num: int | None = None,
        start: int | None = None, max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """Google's results page itself, as HTML."""
        return self._run(calls.search(
            html=True, query=query, url=url, country=country, locale=locale, device=device,
            safe=safe, time_range=time_range, uule=uule, num=num, start=start, pages=None,
            ai_overview=None, format="json", max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    def ai_overview(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        uule: str | None = None, max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> m.AiOverviewSearchResponse:
        """Google's AI Overview for a query, with the pages it cites. `ai_overview` is None when Google gave none."""
        return self._run(calls.ai_overview(
            query=query, country=country, locale=locale, uule=uule, max_attempts=max_attempts,
            request_id=request_id, extra_body=extra_body, timeout=timeout,
        ))

    def resolve(
        self, search: str | m.LightSearchResponse | m.SearchResponse, *,
        links: Sequence[str] | None = None, wait: bool = False, timeout: float | None = None,
    ) -> m.ResolveResponse:
        """The site addresses behind a search's pending `/goto` links. Free.

        Pass the search (or its `search_metadata.id`). With `wait=True` the call is held until
        Google lets the links through (about 150 s after the search).
        """
        return self._run(calls.resolve(search=search, links=links, wait=wait, timeout=timeout))

    # Google News, Images, Videos

    def news(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.NewsSearchResponse:
        """Google News articles for a query, with publisher and publication time."""
        return self._run(calls.tab(
            "/v1/search/news", m.NewsSearchResponse, html=False, query=query, country=country,
            locale=locale, time_range=time_range, safe=safe, start=start, format=format,
            max_attempts=max_attempts, request_id=request_id, extra_body=extra_body,
            timeout=timeout,
        ))

    def news_html(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """Google's News page itself, as HTML."""
        return self._run(calls.tab(
            "/v1/search/news", m.NewsSearchResponse, html=True, query=query, country=country,
            locale=locale, time_range=time_range, safe=safe, start=start, format="json",
            max_attempts=max_attempts, request_id=request_id, extra_body=extra_body,
            timeout=timeout,
        ))

    def images(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.ImagesSearchResponse:
        """About a hundred Google Images results for a query, each with its address, size and page."""
        return self._run(calls.tab(
            "/v1/search/images", m.ImagesSearchResponse, html=False, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=None,
            format=format, max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    def images_html(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None,
        max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """Google's Images page itself, as HTML."""
        return self._run(calls.tab(
            "/v1/search/images", m.ImagesSearchResponse, html=True, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=None,
            format="json", max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    def videos(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.VideosSearchResponse:
        """Google Videos results for a query, with platform, channel, age and length."""
        return self._run(calls.tab(
            "/v1/search/videos", m.VideosSearchResponse, html=False, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=start,
            format=format, max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    def videos_html(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """Google's Videos page itself, as HTML."""
        return self._run(calls.tab(
            "/v1/search/videos", m.VideosSearchResponse, html=True, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=start,
            format="json", max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    # Account (free)

    def usage(self, *, since: str | None = None, from_: When = None, to: When = None) -> m.UsageResponse:
        """Searches, successes, failures and credits over a period within the last 24 hours (`since="6h"`, or `from_`/`to`)."""
        return self._run(calls.usage(since=since, from_=from_, to=to))

    def usage_export(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        cursor: str | None = None, limit: int | None = None,
        order: Literal["asc", "desc"] | None = None,
    ) -> m.ExportResponse:
        """One page of your searches, one row each. `next_cursor` leads to the next page."""
        return self._run(calls.usage_export(
            since=since, from_=from_, to=to, cursor=cursor, limit=limit, order=order
        ))

    def iter_usage(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        order: Literal["asc", "desc"] | None = None, page_size: int = 1000,
    ) -> Iterator[m.Search]:
        """Every search of the period, following `next_cursor` page by page."""
        cursor = None
        while True:
            page = self.usage_export(
                since=since, from_=from_, to=to, cursor=cursor, limit=page_size, order=order
            )
            yield from page.searches
            cursor = page.next_cursor
            if not cursor:
                return

    def limits(self) -> m.ClientLimitsResponse:
        """Your concurrency and per-minute limits, and what is in use now."""
        return self._run(calls.limits())


class AsyncScrapeBeaver:
    """The ScrapeBeaver API, for asyncio. Same methods as `ScrapeBeaver`, awaited.

    >>> async with AsyncScrapeBeaver() as client:
    ...     page = await client.search("coffee shops london", country="GB")
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self._settings = _Settings(api_key, base_url, timeout, max_retries)
        self._http = http_client or httpx.AsyncClient()
        self._owns_http = http_client is None

    async def __aenter__(self) -> AsyncScrapeBeaver:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    async def close(self) -> None:
        if self._owns_http:
            await self._http.aclose()

    async def _run(self, call: Call[Any]) -> Any:
        attempt = 0
        while True:
            try:
                response = await self._http.send(self._settings.request(self._http, call))
            except httpx.TransportError as exc:
                if attempt >= self._settings.max_retries:
                    raise connection_error(call, exc) from exc
                await asyncio.sleep(retry_wait(attempt, None) or 0)
                attempt += 1
                continue
            wait = None if attempt >= self._settings.max_retries else retry_wait(attempt, response)
            if response.is_success or wait is None:
                return result(call, response)
            await asyncio.sleep(wait)
            attempt += 1

    async def search(
        self, query: str | None = None, *, url: str | None = None, country: str | None = None,
        locale: str | None = None, device: Device | None = None, safe: Safe | None = None,
        time_range: TimeRange | None = None, uule: str | None = None, num: int | None = None,
        start: int | None = None, pages: int | None = None, ai_overview: bool | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.LightSearchResponse:
        """See `ScrapeBeaver.search`."""
        return await self._run(calls.search(
            html=False, query=query, url=url, country=country, locale=locale, device=device,
            safe=safe, time_range=time_range, uule=uule, num=num, start=start, pages=pages,
            ai_overview=ai_overview, format=format, max_attempts=max_attempts,
            request_id=request_id, extra_body=extra_body, timeout=timeout,
        ))

    async def search_html(
        self, query: str | None = None, *, url: str | None = None, country: str | None = None,
        locale: str | None = None, device: Device | None = None, safe: Safe | None = None,
        time_range: TimeRange | None = None, uule: str | None = None, num: int | None = None,
        start: int | None = None, max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """See `ScrapeBeaver.search_html`."""
        return await self._run(calls.search(
            html=True, query=query, url=url, country=country, locale=locale, device=device,
            safe=safe, time_range=time_range, uule=uule, num=num, start=start, pages=None,
            ai_overview=None, format="json", max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    async def ai_overview(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        uule: str | None = None, max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> m.AiOverviewSearchResponse:
        """See `ScrapeBeaver.ai_overview`."""
        return await self._run(calls.ai_overview(
            query=query, country=country, locale=locale, uule=uule, max_attempts=max_attempts,
            request_id=request_id, extra_body=extra_body, timeout=timeout,
        ))

    async def resolve(
        self, search: str | m.LightSearchResponse | m.SearchResponse, *,
        links: Sequence[str] | None = None, wait: bool = False, timeout: float | None = None,
    ) -> m.ResolveResponse:
        """See `ScrapeBeaver.resolve`."""
        return await self._run(calls.resolve(search=search, links=links, wait=wait, timeout=timeout))

    async def news(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.NewsSearchResponse:
        """See `ScrapeBeaver.news`."""
        return await self._run(calls.tab(
            "/v1/search/news", m.NewsSearchResponse, html=False, query=query, country=country,
            locale=locale, time_range=time_range, safe=safe, start=start, format=format,
            max_attempts=max_attempts, request_id=request_id, extra_body=extra_body,
            timeout=timeout,
        ))

    async def news_html(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """See `ScrapeBeaver.news_html`."""
        return await self._run(calls.tab(
            "/v1/search/news", m.NewsSearchResponse, html=True, query=query, country=country,
            locale=locale, time_range=time_range, safe=safe, start=start, format="json",
            max_attempts=max_attempts, request_id=request_id, extra_body=extra_body,
            timeout=timeout,
        ))

    async def images(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.ImagesSearchResponse:
        """See `ScrapeBeaver.images`."""
        return await self._run(calls.tab(
            "/v1/search/images", m.ImagesSearchResponse, html=False, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=None,
            format=format, max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    async def images_html(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None,
        max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """See `ScrapeBeaver.images_html`."""
        return await self._run(calls.tab(
            "/v1/search/images", m.ImagesSearchResponse, html=True, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=None,
            format="json", max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    async def videos(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        format: JsonFormat = "json", max_attempts: int | None = None,
        request_id: str | None = None, extra_body: Mapping[str, Any] | None = None,
        timeout: float | None = None,
    ) -> m.VideosSearchResponse:
        """See `ScrapeBeaver.videos`."""
        return await self._run(calls.tab(
            "/v1/search/videos", m.VideosSearchResponse, html=False, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=start,
            format=format, max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    async def videos_html(
        self, query: str, *, country: str | None = None, locale: str | None = None,
        time_range: TimeRange | None = None, safe: Safe | None = None, start: int | None = None,
        max_attempts: int | None = None, request_id: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> HtmlPage:
        """See `ScrapeBeaver.videos_html`."""
        return await self._run(calls.tab(
            "/v1/search/videos", m.VideosSearchResponse, html=True, query=query,
            country=country, locale=locale, time_range=time_range, safe=safe, start=start,
            format="json", max_attempts=max_attempts, request_id=request_id,
            extra_body=extra_body, timeout=timeout,
        ))

    async def usage(self, *, since: str | None = None, from_: When = None, to: When = None) -> m.UsageResponse:
        """See `ScrapeBeaver.usage`."""
        return await self._run(calls.usage(since=since, from_=from_, to=to))

    async def usage_export(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        cursor: str | None = None, limit: int | None = None,
        order: Literal["asc", "desc"] | None = None,
    ) -> m.ExportResponse:
        """See `ScrapeBeaver.usage_export`."""
        return await self._run(calls.usage_export(
            since=since, from_=from_, to=to, cursor=cursor, limit=limit, order=order
        ))

    async def iter_usage(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        order: Literal["asc", "desc"] | None = None, page_size: int = 1000,
    ) -> AsyncIterator[m.Search]:
        """See `ScrapeBeaver.iter_usage`."""
        cursor = None
        while True:
            page = await self.usage_export(
                since=since, from_=from_, to=to, cursor=cursor, limit=page_size, order=order
            )
            for row in page.searches:
                yield row
            cursor = page.next_cursor
            if not cursor:
                return

    async def limits(self) -> m.ClientLimitsResponse:
        """See `ScrapeBeaver.limits`."""
        return await self._run(calls.limits())
