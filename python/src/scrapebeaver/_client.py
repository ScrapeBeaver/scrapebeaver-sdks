from __future__ import annotations

import asyncio
import time
from collections.abc import AsyncIterator, Iterator, Mapping, Sequence
from datetime import date, datetime
from typing import Any, Literal, TypeVar

import httpx

from . import _calls as calls
from . import models as m
from ._calls import Device, JsonFormat, LlmExportStatus, LlmStatus, Safe, TimeRange
from ._core import (
    DEFAULT_MAX_RETRIES,
    DEFAULT_TIMEOUT,
    LLM_ASK_TIMEOUT,
    LLM_CREATE_WAIT_MAX,
    LLM_GET_WAIT_MAX,
    RESOLVE_POLL_DEFAULT,
    RESOLVE_WAIT_TIMEOUT,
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
Prompts = Sequence[str | Mapping[str, Any]]
UNFINISHED = ("queued", "running")


def _task_id(task: str | m.LlmTask) -> str:
    return task if isinstance(task, str) else task.id


def _pause(answer: m.ResolveResponse, deadline: float) -> float | None:
    """Seconds to wait before reading a pending resolve again, or None when the time is up."""
    left = deadline - time.monotonic()
    if answer.status != "pending" or left <= 0:
        return None
    return min(float(answer.retry_after or RESOLVE_POLL_DEFAULT), left)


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
        self.llm = LLM(self)
        """ChatGPT, Gemini and Meta AI answers, with their sources."""
        self.account = Account(self)
        """The credits every product spends."""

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

        Pass the search (or its `search_metadata.id`), right after it. The links are queued and
        their addresses come in one by one, all of a page's in 40-75 s: the answer is `pending`
        until then, and `resolved()` reads it again. With `wait=True` this reads it again after each
        `retry_after` until it is `complete`, for `timeout` seconds at most (200 by default).
        """
        answer: m.ResolveResponse = self._run(calls.resolve(search=search, links=links))
        if wait:
            deadline = time.monotonic() + (timeout or RESOLVE_WAIT_TIMEOUT)
            while (pause := _pause(answer, deadline)) is not None:
                time.sleep(pause)
                answer = self._run(calls.resolved(search=search))
        return answer

    def resolved(self, search: str | m.LightSearchResponse | m.SearchResponse) -> m.ResolveResponse:
        """What a search's `/goto` links resolved to so far (after `resolve`). Free; Google is not asked."""
        return self._run(calls.resolved(search=search))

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

    # Search usage and limits (free)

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
        self.llm = AsyncLLM(self)
        """See `ScrapeBeaver.llm`."""
        self.account = AsyncAccount(self)
        """See `ScrapeBeaver.account`."""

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
        answer: m.ResolveResponse = await self._run(calls.resolve(search=search, links=links))
        if wait:
            deadline = time.monotonic() + (timeout or RESOLVE_WAIT_TIMEOUT)
            while (pause := _pause(answer, deadline)) is not None:
                await asyncio.sleep(pause)
                answer = await self._run(calls.resolved(search=search))
        return answer

    async def resolved(self, search: str | m.LightSearchResponse | m.SearchResponse) -> m.ResolveResponse:
        """See `ScrapeBeaver.resolved`."""
        return await self._run(calls.resolved(search=search))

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


class LLM:
    """ChatGPT, Gemini and Meta AI answers, with their sources: `client.llm`.

    A task is one prompt asked of one engine. Only an answer is charged (`price_credits` of
    `engines()`); a task that fails, expires or is cancelled costs nothing.

    >>> task = client.llm.ask("chatgpt", "Best CRM for a 10-person sales team?")
    >>> task.answer.markdown, [s.url for s in task.sources]
    """

    def __init__(self, client: ScrapeBeaver) -> None:
        self._run = client._run

    def ask(
        self, engine: str, prompt: str, *, tag: str | None = None, timeout: float = LLM_ASK_TIMEOUT,
        idempotency_key: str | None = None, extra_body: Mapping[str, Any] | None = None,
    ) -> m.LlmTask:
        """Ask and wait for the answer: the task once it has finished, or as it is after `timeout` seconds.

        Check `status`: `completed` has `answer` and `sources`; `failed` and `expired` have
        `outcome` and `error`. Engines answer in 25-60 s (`engines()` says how long each takes).
        """
        deadline = time.monotonic() + timeout
        task = self.create(
            engine, prompt, tag=tag, wait_seconds=int(min(LLM_CREATE_WAIT_MAX, timeout)),
            idempotency_key=idempotency_key, extra_body=extra_body,
        )
        while task.status in UNFINISHED and (left := deadline - time.monotonic()) >= 1:
            task = self.get(task, wait_seconds=int(min(LLM_GET_WAIT_MAX, left)))
        return task

    def create(
        self, engine: str, prompt: str, *, tag: str | None = None, wait_seconds: int | None = None,
        deadline_seconds: int | None = None, idempotency_key: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> m.LlmTask:
        """Create a task and return it at once (or after up to `wait_seconds`, at most 90, if it finishes by then).

        Read it later with `get()`. The SDK sends an `Idempotency-Key` (yours, or a new one), so
        a retry never creates or charges a task twice.
        """
        return self._run(calls.llm_create(
            engine=engine, prompt=prompt, tag=tag, wait_seconds=wait_seconds,
            deadline_seconds=deadline_seconds, idempotency_key=idempotency_key, extra_body=extra_body,
            timeout=timeout,
        ))

    def bulk(
        self, engine: str, prompts: Prompts, *, deadline_seconds: int | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> list[m.LlmTask]:
        """Create up to 500 tasks for one engine at once, all or none; read them with `get()` or `tasks()`.

        Each prompt is a string, or a dict with `prompt` and optionally `tag` and `idempotency_key`.
        """
        page: m.LlmBulkResponse = self._run(calls.llm_bulk(
            engine=engine, prompts=prompts, deadline_seconds=deadline_seconds, extra_body=extra_body,
            timeout=timeout,
        ))
        return page.tasks

    def get(self, task: str | m.LlmTask, *, wait_seconds: int | None = None) -> m.LlmTask:
        """A task, finished or not. With `wait_seconds` (at most 30) the call waits for it to finish."""
        return self._run(calls.llm_get(task_id=_task_id(task), wait_seconds=wait_seconds))

    def cancel(self, task: str | m.LlmTask) -> m.LlmTask:
        """Cancel a task that has not finished; nothing is charged for it."""
        return self._run(calls.llm_cancel(task_id=_task_id(task)))

    def tasks(
        self, *, engine: str | None = None, status: LlmStatus | None = None, tag: str | None = None,
        since: When = None, cursor: str | None = None, limit: int | None = None,
    ) -> m.LlmTaskPage:
        """One page of your tasks, newest first. `next_cursor` leads to the next page."""
        return self._run(calls.llm_tasks(
            engine=engine, status=status, tag=tag, since=since, cursor=cursor, limit=limit
        ))

    def iter_tasks(
        self, *, engine: str | None = None, status: LlmStatus | None = None, tag: str | None = None,
        since: When = None, page_size: int = 100,
    ) -> Iterator[m.LlmTask]:
        """Every task that matches, newest first, following `next_cursor` page by page."""
        cursor = None
        while True:
            page = self.tasks(engine=engine, status=status, tag=tag, since=since, cursor=cursor, limit=page_size)
            yield from page.tasks
            cursor = page.next_cursor
            if not cursor:
                return

    def engines(self) -> list[m.LlmEngineAvailability]:
        """The engines and countries available now, with the price of an answer and how long one takes."""
        answer: m.LlmEngineList = self._run(calls.llm_engines())
        return answer.engines

    def usage(self, *, since: str | None = None, from_: When = None, to: When = None) -> m.LlmUsageResponse:
        """Tasks, answers, failures and credits over a period (`since="7d"`, or `from_`/`to`; 31 days at most)."""
        return self._run(calls.llm_usage(since=since, from_=from_, to=to))

    def usage_export(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        status: Sequence[LlmExportStatus] | None = None, cursor: str | None = None,
        limit: int | None = None, order: Literal["asc", "desc"] | None = None,
    ) -> m.LlmUsageExport:
        """One page of your tasks of a period, one row each. `next_cursor` leads to the next page."""
        return self._run(calls.llm_usage_export(
            since=since, from_=from_, to=to, status=status, cursor=cursor, limit=limit, order=order
        ))

    def iter_usage(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        status: Sequence[LlmExportStatus] | None = None, order: Literal["asc", "desc"] | None = None,
        page_size: int = 1000,
    ) -> Iterator[m.LlmUsageTask]:
        """Every task of the period, following `next_cursor` page by page."""
        cursor = None
        while True:
            page = self.usage_export(
                since=since, from_=from_, to=to, status=status, cursor=cursor, limit=page_size, order=order
            )
            yield from page.tasks
            cursor = page.next_cursor
            if not cursor:
                return

    def limits(self) -> m.LlmLimitsResponse:
        """Your LLM limits (tasks at once, per minute, running in parallel), and what is in use now."""
        return self._run(calls.llm_limits())


class Account:
    """The credits every product spends: `client.account`."""

    def __init__(self, client: ScrapeBeaver) -> None:
        self._run = client._run

    def balance(self) -> m.BalanceResponse:
        """Credits you can spend now (`available`), what is reserved for work running, and the month's allowance."""
        return self._run(calls.balance())

    def ledger(
        self, *, product: str | None = None, since: When = None, cursor: str | None = None,
        limit: int | None = None,
    ) -> m.LedgerResponse:
        """One page of your credit history, newest first: plans bought, credits spent per product."""
        return self._run(calls.ledger(product=product, since=since, cursor=cursor, limit=limit))

    def iter_ledger(
        self, *, product: str | None = None, since: When = None, page_size: int = 100
    ) -> Iterator[m.LedgerLineResponse]:
        """Every line of your credit history, following `next_cursor` page by page."""
        cursor = None
        while True:
            page = self.ledger(product=product, since=since, cursor=cursor, limit=page_size)
            yield from page.lines
            cursor = page.next_cursor
            if not cursor:
                return


class AsyncLLM:
    """See `LLM`: the same methods, awaited."""

    def __init__(self, client: AsyncScrapeBeaver) -> None:
        self._run = client._run

    async def ask(
        self, engine: str, prompt: str, *, tag: str | None = None, timeout: float = LLM_ASK_TIMEOUT,
        idempotency_key: str | None = None, extra_body: Mapping[str, Any] | None = None,
    ) -> m.LlmTask:
        """See `LLM.ask`."""
        deadline = time.monotonic() + timeout
        task = await self.create(
            engine, prompt, tag=tag, wait_seconds=int(min(LLM_CREATE_WAIT_MAX, timeout)),
            idempotency_key=idempotency_key, extra_body=extra_body,
        )
        while task.status in UNFINISHED and (left := deadline - time.monotonic()) >= 1:
            task = await self.get(task, wait_seconds=int(min(LLM_GET_WAIT_MAX, left)))
        return task

    async def create(
        self, engine: str, prompt: str, *, tag: str | None = None, wait_seconds: int | None = None,
        deadline_seconds: int | None = None, idempotency_key: str | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> m.LlmTask:
        """See `LLM.create`."""
        return await self._run(calls.llm_create(
            engine=engine, prompt=prompt, tag=tag, wait_seconds=wait_seconds,
            deadline_seconds=deadline_seconds, idempotency_key=idempotency_key, extra_body=extra_body,
            timeout=timeout,
        ))

    async def bulk(
        self, engine: str, prompts: Prompts, *, deadline_seconds: int | None = None,
        extra_body: Mapping[str, Any] | None = None, timeout: float | None = None,
    ) -> list[m.LlmTask]:
        """See `LLM.bulk`."""
        page: m.LlmBulkResponse = await self._run(calls.llm_bulk(
            engine=engine, prompts=prompts, deadline_seconds=deadline_seconds, extra_body=extra_body,
            timeout=timeout,
        ))
        return page.tasks

    async def get(self, task: str | m.LlmTask, *, wait_seconds: int | None = None) -> m.LlmTask:
        """See `LLM.get`."""
        return await self._run(calls.llm_get(task_id=_task_id(task), wait_seconds=wait_seconds))

    async def cancel(self, task: str | m.LlmTask) -> m.LlmTask:
        """See `LLM.cancel`."""
        return await self._run(calls.llm_cancel(task_id=_task_id(task)))

    async def tasks(
        self, *, engine: str | None = None, status: LlmStatus | None = None, tag: str | None = None,
        since: When = None, cursor: str | None = None, limit: int | None = None,
    ) -> m.LlmTaskPage:
        """See `LLM.tasks`."""
        return await self._run(calls.llm_tasks(
            engine=engine, status=status, tag=tag, since=since, cursor=cursor, limit=limit
        ))

    async def iter_tasks(
        self, *, engine: str | None = None, status: LlmStatus | None = None, tag: str | None = None,
        since: When = None, page_size: int = 100,
    ) -> AsyncIterator[m.LlmTask]:
        """See `LLM.iter_tasks`."""
        cursor = None
        while True:
            page = await self.tasks(
                engine=engine, status=status, tag=tag, since=since, cursor=cursor, limit=page_size
            )
            for task in page.tasks:
                yield task
            cursor = page.next_cursor
            if not cursor:
                return

    async def engines(self) -> list[m.LlmEngineAvailability]:
        """See `LLM.engines`."""
        answer: m.LlmEngineList = await self._run(calls.llm_engines())
        return answer.engines

    async def usage(
        self, *, since: str | None = None, from_: When = None, to: When = None
    ) -> m.LlmUsageResponse:
        """See `LLM.usage`."""
        return await self._run(calls.llm_usage(since=since, from_=from_, to=to))

    async def usage_export(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        status: Sequence[LlmExportStatus] | None = None, cursor: str | None = None,
        limit: int | None = None, order: Literal["asc", "desc"] | None = None,
    ) -> m.LlmUsageExport:
        """See `LLM.usage_export`."""
        return await self._run(calls.llm_usage_export(
            since=since, from_=from_, to=to, status=status, cursor=cursor, limit=limit, order=order
        ))

    async def iter_usage(
        self, *, since: str | None = None, from_: When = None, to: When = None,
        status: Sequence[LlmExportStatus] | None = None, order: Literal["asc", "desc"] | None = None,
        page_size: int = 1000,
    ) -> AsyncIterator[m.LlmUsageTask]:
        """See `LLM.iter_usage`."""
        cursor = None
        while True:
            page = await self.usage_export(
                since=since, from_=from_, to=to, status=status, cursor=cursor, limit=page_size, order=order
            )
            for row in page.tasks:
                yield row
            cursor = page.next_cursor
            if not cursor:
                return

    async def limits(self) -> m.LlmLimitsResponse:
        """See `LLM.limits`."""
        return await self._run(calls.llm_limits())


class AsyncAccount:
    """See `Account`: the same methods, awaited."""

    def __init__(self, client: AsyncScrapeBeaver) -> None:
        self._run = client._run

    async def balance(self) -> m.BalanceResponse:
        """See `Account.balance`."""
        return await self._run(calls.balance())

    async def ledger(
        self, *, product: str | None = None, since: When = None, cursor: str | None = None,
        limit: int | None = None,
    ) -> m.LedgerResponse:
        """See `Account.ledger`."""
        return await self._run(calls.ledger(product=product, since=since, cursor=cursor, limit=limit))

    async def iter_ledger(
        self, *, product: str | None = None, since: When = None, page_size: int = 100
    ) -> AsyncIterator[m.LedgerLineResponse]:
        """See `Account.iter_ledger`."""
        cursor = None
        while True:
            page = await self.ledger(product=product, since=since, cursor=cursor, limit=page_size)
            for line in page.lines:
                yield line
            cursor = page.next_cursor
            if not cursor:
                return
