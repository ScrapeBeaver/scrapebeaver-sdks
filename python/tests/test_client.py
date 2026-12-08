from __future__ import annotations

import json

import httpx
import pytest
import respx

import scrapebeaver
from scrapebeaver import AsyncScrapeBeaver, ScrapeBeaver

BASE = "https://api.scrapebeaver.com"

PAGE = {
    "search_metadata": {"id": "s-1", "status": "Success", "verdict": "ok", "total_time_taken": 1.2},
    "search_parameters": {"engine": "google", "q": "coffee"},
    "search_information": {"total_results": 100},
    "organic_results": [{"position": 1, "title": "Coffee", "link": "https://example.com/"}],
    "organic_success": True,
    "pagination": {"current": 1, "next_start": 10},
}


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> list[float]:
    waits: list[float] = []
    monkeypatch.setattr("scrapebeaver._client.time.sleep", waits.append)

    async def asleep(seconds: float) -> None:
        waits.append(seconds)

    monkeypatch.setattr("scrapebeaver._client.asyncio.sleep", asleep)
    monkeypatch.delenv("SCRAPEBEAVER_API_KEY", raising=False)
    monkeypatch.delenv("SCRAPEBEAVER_KEY", raising=False)
    monkeypatch.delenv("SCRAPEBEAVER_BASE_URL", raising=False)
    return waits


def client(**kw: object) -> ScrapeBeaver:
    return ScrapeBeaver("test-key", **kw)  # type: ignore[arg-type]


def body(call: respx.models.Call) -> dict:
    return json.loads(call.request.content)


@respx.mock
def test_search_sends_the_api_names_and_returns_a_typed_page() -> None:
    route = respx.post(f"{BASE}/v1/search/light").respond(200, json=PAGE)

    page = client().search("coffee", country="GB", time_range="week", pages=2)

    assert page.organic_success and page.organic_results[0].link == "https://example.com/"
    assert page.pagination.next_start == 10
    sent = body(route.calls[0])
    assert {k: v for k, v in sent.items() if k != "request_id"} == {
        "query": "coffee", "country": "GB", "time_range": "week", "pages": 2,
    }
    assert len(sent["request_id"]) == 36
    headers = route.calls[0].request.headers
    assert headers["X-API-Key"] == "test-key"
    assert headers["User-Agent"] == f"scrapebeaver-python/{scrapebeaver.__version__}"


@respx.mock
def test_new_fields_from_the_api_are_kept() -> None:
    respx.post(f"{BASE}/v1/search/light").respond(200, json={**PAGE, "shopping": [{"x": 1}]})
    page = client().search("coffee")
    assert page.model_extra == {"shopping": [{"x": 1}]}


@respx.mock
def test_extra_body_passes_parameters_the_sdk_does_not_know_yet() -> None:
    route = respx.post(f"{BASE}/v1/search/light").respond(200, json=PAGE)
    client().search("coffee", extra_body={"google_domain": "google.co.uk"}, request_id="mine")
    assert body(route.calls[0]) == {"query": "coffee", "google_domain": "google.co.uk", "request_id": "mine"}


def test_query_or_url() -> None:
    with pytest.raises(ValueError):
        client().search()
    with pytest.raises(ValueError):
        client().search("coffee", url="https://www.google.com/search?q=coffee")


@respx.mock
def test_search_html_returns_the_page_and_its_headers() -> None:
    route = respx.post(f"{BASE}/v1/search/light").respond(
        200, text="<html>coffee</html>", headers={"X-Search-Id": "s-9", "X-Verdict": "ok"}
    )
    page = client().search_html("coffee")
    assert page == scrapebeaver.HtmlPage(html="<html>coffee</html>", search_id="s-9", verdict="ok")
    assert body(route.calls[0])["format"] == "html"


@respx.mock
def test_retries_after_503_with_retry_after_using_the_same_request_id(no_sleep: list[float]) -> None:
    route = respx.post(f"{BASE}/v1/search/light").mock(side_effect=[
        httpx.Response(503, json={"detail": "busy", "retry_after": 2}, headers={"Retry-After": "2"}),
        httpx.Response(200, json=PAGE),
    ])
    client().search("coffee")
    assert no_sleep == [2.0]
    ids = {body(c)["request_id"] for c in route.calls}
    assert len(route.calls) == 2 and len(ids) == 1


@respx.mock
def test_503_without_retry_after_is_final() -> None:
    respx.post(f"{BASE}/v1/search/light").respond(503, json={"detail": "no ready profile"})
    with pytest.raises(scrapebeaver.ServiceUnavailableError) as e:
        client().search("coffee")
    assert e.value.retry_after is None and e.value.detail == "no ready profile"


@respx.mock
def test_rate_limit_is_waited_out(no_sleep: list[float]) -> None:
    respx.post(f"{BASE}/v1/search/light").mock(side_effect=[
        httpx.Response(429, json={"detail": "x", "limit": "rate", "allowed": 60, "retry_after": 7}),
        httpx.Response(200, json=PAGE),
    ])
    client().search("coffee")
    assert no_sleep == [7.0]


@respx.mock
def test_monthly_limit_is_raised_at_once() -> None:
    route = respx.post(f"{BASE}/v1/search/light").respond(
        429, json={"detail": "used", "limit": "monthly", "allowed": 100, "retry_after": 99999}
    )
    with pytest.raises(scrapebeaver.RateLimitError) as e:
        client().search("coffee")
    assert (e.value.limit, e.value.allowed, len(route.calls)) == ("monthly", 100, 1)


@respx.mock
def test_402_says_the_credits_are_used() -> None:
    respx.post(f"{BASE}/v1/search/light").respond(
        402, json={"detail": "credits used", "limit": "credits", "balance": 0}
    )
    with pytest.raises(scrapebeaver.InsufficientCreditsError) as e:
        client().search("coffee")
    assert e.value.balance == 0 and e.value.status == 402 and e.value.request_id


@respx.mock
def test_502_carries_the_typed_answer_and_is_not_retried() -> None:
    failed = {
        "search_metadata": {"id": "n-1", "status": "Error", "verdict": "captcha", "total_time_taken": 3},
        "search_parameters": {"q": "coffee"},
        "news_results": [],
        "pagination": {"current": 1},
    }
    route = respx.post(f"{BASE}/v1/search/news").respond(502, json=failed)
    with pytest.raises(scrapebeaver.SearchFailedError) as e:
        client().news("coffee")
    assert e.value.verdict == "captcha"
    assert isinstance(e.value.response, scrapebeaver.models.NewsSearchResponse)
    assert len(route.calls) == 1


@respx.mock
def test_422_lists_what_is_wrong() -> None:
    respx.post(f"{BASE}/v1/search/light").respond(422, json={"detail": [
        {"loc": ["body", "start"], "msg": "Input should be a multiple of 10", "type": "multiple_of"}
    ]})
    with pytest.raises(scrapebeaver.InvalidRequestError, match="start: Input should be a multiple of 10"):
        client().search("coffee", start=5)


@respx.mock
def test_401() -> None:
    respx.get(f"{BASE}/v1/limits").respond(401, json={"detail": "Invalid API key"})
    with pytest.raises(scrapebeaver.AuthenticationError, match="Invalid API key"):
        client().limits()


@respx.mock
def test_409_on_a_first_attempt_is_raised() -> None:
    respx.post(f"{BASE}/v1/search/light").respond(409, json={"detail": "used for another search"})
    with pytest.raises(scrapebeaver.ConflictError):
        client().search("coffee", request_id="reused")


@respx.mock
def test_connection_errors_are_retried_and_a_409_after_one_means_still_running(no_sleep: list[float]) -> None:
    route = respx.post(f"{BASE}/v1/search/light").mock(side_effect=[
        httpx.ConnectError("reset"),
        httpx.Response(409, json={"detail": "first request is still running"}),
        httpx.Response(200, json=PAGE),
    ])
    client().search("coffee")
    assert len(route.calls) == 3 and len(no_sleep) == 2


@respx.mock
def test_retries_stop_at_max_retries() -> None:
    route = respx.post(f"{BASE}/v1/search/light").mock(side_effect=httpx.ConnectTimeout("slow"))
    with pytest.raises(scrapebeaver.APITimeoutError):
        client(max_retries=1).search("coffee")
    assert len(route.calls) == 2


@respx.mock
def test_resolve_takes_the_search_itself_and_waits_long_enough() -> None:
    route = respx.post(f"{BASE}/v1/resolve").respond(200, json={
        "id": "s-1", "status": "complete", "retry_after": None,
        "links": [{"position": 4, "link": "https://www.google.com/goto?url=x", "url": "https://example.com"}],
    })
    page = scrapebeaver.models.LightSearchResponse.model_validate(PAGE)
    answer = client().resolve(page, wait=True)
    assert answer.links[0].url == "https://example.com"
    assert body(route.calls[0]) == {"id": "s-1", "wait": True}
    assert route.calls[0].request.extensions["timeout"]["read"] == 200.0


@respx.mock
def test_iter_usage_follows_the_cursor() -> None:
    row = {
        "request_id": "r", "query": "q", "country": "us", "key": "k", "key_label": "main",
        "tier": "light", "requested_at": "2026-12-08T10:00:00Z", "status": "ok", "success": True,
        "results": 10, "verdict": "ok", "attempts": 1, "duration_ms": 900, "bandwidth_bytes": 1,
        "page": 1, "gl": "us", "hl": "en",
    }
    route = respx.get(f"{BASE}/v1/usage/export").mock(side_effect=[
        httpx.Response(200, json={"period": {}, "searches": [row, row], "next_cursor": "c2"}),
        httpx.Response(200, json={"period": {}, "searches": [row], "next_cursor": None}),
    ])
    rows = list(client().iter_usage(since="7d"))
    assert len(rows) == 3
    assert route.calls[1].request.url.params["cursor"] == "c2"
    assert route.calls[0].request.url.params["since"] == "7d"


def test_no_key_fails_at_once_and_says_where_to_get_one() -> None:
    with pytest.raises(scrapebeaver.AuthenticationError, match="SCRAPEBEAVER_API_KEY"):
        ScrapeBeaver()


def test_key_and_base_url_from_the_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SCRAPEBEAVER_KEY", "from-env")
    monkeypatch.setenv("SCRAPEBEAVER_BASE_URL", "https://dev.example.com/")
    c = ScrapeBeaver()
    assert (c._settings.api_key, c._settings.base_url) == ("from-env", "https://dev.example.com")


@respx.mock
async def test_async_client(no_sleep: list[float]) -> None:
    respx.post(f"{BASE}/v1/search/light").mock(side_effect=[
        httpx.Response(503, json={"detail": "busy"}, headers={"Retry-After": "1"}),
        httpx.Response(200, json=PAGE),
    ])
    async with AsyncScrapeBeaver("test-key") as c:
        page = await c.search("coffee")
    assert page.organic_results[0].position == 1 and no_sleep == [1.0]


@respx.mock
def test_an_answer_the_sdk_does_not_fully_know_is_returned_with_a_warning() -> None:
    respx.post(f"{BASE}/v1/search/light").respond(200, json={**PAGE, "organic_success": "maybe"})
    with pytest.warns(UserWarning, match="Upgrading the SDK"):
        page = client().search("coffee")
    assert page.organic_success == "maybe"
