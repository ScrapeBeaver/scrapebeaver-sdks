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
    respx.get(f"{BASE}/v1/search/limits").respond(401, json={"detail": "Invalid API key"})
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
def test_resolve_takes_the_search_itself_and_waiting_reads_it_again_after_retry_after(
    no_sleep: list[float],
) -> None:
    link = {"position": 4, "link": "https://www.google.com/goto?url=x", "url": None}
    queued = respx.post(f"{BASE}/v1/resolve").respond(202, json={
        "id": "s-1", "status": "pending", "retry_after": 40, "links": [link],
    })
    read = respx.get(f"{BASE}/v1/resolve/s-1").mock(side_effect=[
        httpx.Response(200, json={"id": "s-1", "status": "pending", "retry_after": 15, "links": [link]}),
        httpx.Response(200, json={"id": "s-1", "status": "complete", "retry_after": None,
                                  "links": [{**link, "url": "https://example.com"}]}),
    ])
    page = scrapebeaver.models.LightSearchResponse.model_validate(PAGE)
    answer = client().resolve(page, wait=True)
    assert answer.status == "complete" and answer.links[0].url == "https://example.com"
    assert body(queued.calls[0]) == {"id": "s-1"}
    assert len(read.calls) == 2 and no_sleep == [40.0, 15.0]


@respx.mock
def test_resolve_without_waiting_answers_at_once() -> None:
    respx.post(f"{BASE}/v1/resolve").respond(202, json={"id": "s-1", "status": "pending", "retry_after": 40, "links": []})
    assert client().resolve("s-1").status == "pending"


@respx.mock
def test_iter_usage_follows_the_cursor() -> None:
    row = {
        "request_id": "r", "query": "q", "country": "us", "key": "k", "key_label": "main",
        "tier": "light", "requested_at": "2026-12-08T10:00:00Z", "status": "ok", "success": True,
        "results": 10, "verdict": "ok", "attempts": 1, "duration_ms": 900, "bandwidth_bytes": 1,
        "page": 1, "gl": "us", "hl": "en",
    }
    route = respx.get(f"{BASE}/v1/search/usage/export").mock(side_effect=[
        httpx.Response(200, json={"period": {}, "searches": [row, row], "next_cursor": "c2"}),
        httpx.Response(200, json={"period": {}, "searches": [row], "next_cursor": None}),
    ])
    rows = list(client().iter_usage(since="6h"))
    assert len(rows) == 3
    assert route.calls[1].request.url.params["cursor"] == "c2"
    assert route.calls[0].request.url.params["since"] == "6h"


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


TASK = {
    "id": "t-1", "engine": "chatgpt", "country": "us", "prompt": "best crm", "tag": None,
    "status": "queued", "outcome": None, "created_at": "2026-12-10T10:00:00Z", "completed_at": None,
    "answer": None, "sources": [], "credits_charged": 0, "receipt": None, "error": None,
}
DONE = {
    **TASK, "status": "completed", "outcome": "answer", "completed_at": "2026-12-10T10:00:30Z",
    "answer": {"markdown": "**HubSpot**", "text": "HubSpot", "model": "gpt", "web_search": True},
    "sources": [{"position": 1, "url": "https://example.com", "title": "CRM", "domain": "example.com", "cited": True}],
    "credits_charged": 2,
}


@respx.mock
def test_llm_ask_creates_with_a_wait_and_reads_until_it_finishes() -> None:
    create = respx.post(f"{BASE}/v1/llm/chatgpt/tasks").respond(202, json=TASK)
    read = respx.get(f"{BASE}/v1/llm/tasks/t-1").mock(side_effect=[
        httpx.Response(200, json={**TASK, "status": "running"}), httpx.Response(200, json=DONE),
    ])
    task = client().llm.ask("chatgpt", "best crm", tag="crm")
    assert task.status == "completed" and task.answer.text == "HubSpot" and task.sources[0].cited
    sent = create.calls[0].request
    assert body(create.calls[0]) == {"prompt": "best crm", "tag": "crm", "wait_seconds": 90}
    assert len(sent.headers["Idempotency-Key"]) == 36
    assert sent.extensions["timeout"]["read"] == 120.0
    assert read.calls[0].request.url.params["wait_seconds"] == "30"
    assert len(read.calls) == 2


@respx.mock
def test_llm_create_retries_with_the_same_idempotency_key(no_sleep: list[float]) -> None:
    route = respx.post(f"{BASE}/v1/llm/gemini/tasks").mock(side_effect=[
        httpx.ConnectError("reset"),
        httpx.Response(409, json={"error": {"code": "idempotency_in_progress", "message": "still running",
                                            "retryable": True, "request_id": "r"}}),
        httpx.Response(202, json={**TASK, "engine": "gemini"}),
    ])
    client().llm.create("gemini", "best crm")
    keys = {c.request.headers["Idempotency-Key"] for c in route.calls}
    assert len(route.calls) == 3 and len(keys) == 1


@respx.mock
def test_llm_errors_in_their_own_format() -> None:
    respx.post(f"{BASE}/v1/llm/chatgpt/tasks").respond(402, json={
        "error": {"code": "insufficient_credits", "message": "Not enough credits", "retryable": False,
                  "request_id": "req-9"},
    })
    with pytest.raises(scrapebeaver.InsufficientCreditsError, match="Not enough credits") as e:
        client().llm.create("chatgpt", "x")
    assert e.value.code == "insufficient_credits" and e.value.detail == "Not enough credits"


@respx.mock
def test_llm_rate_limit_is_waited_out(no_sleep: list[float]) -> None:
    route = respx.get(f"{BASE}/v1/llm/limits").mock(side_effect=[
        httpx.Response(429, headers={"Retry-After": "3"},
                       json={"error": {"code": "rate_limited", "message": "slow down", "retryable": True}}),
        httpx.Response(200, json={"concurrency": {"limit": 5, "in_flight": 0}, "rate": {"limit": 5, "used": 1},
                                  "parallel": {"limit": 1, "running": 0}, "bulk_max_items": 500,
                                  "wait_max_seconds": 90}),
    ])
    assert client().llm.limits().bulk_max_items == 500
    assert len(route.calls) == 2 and no_sleep == [3.0]


@respx.mock
def test_llm_bulk_gives_every_prompt_its_own_key() -> None:
    route = respx.post(f"{BASE}/v1/llm/meta_ai/tasks/bulk").respond(202, json={"tasks": [TASK, TASK]})
    tasks = client().llm.bulk("meta_ai", ["a", {"prompt": "b", "tag": "t", "idempotency_key": "mine"}])
    items = body(route.calls[0])["items"]
    assert len(tasks) == 2 and items[0]["prompt"] == "a" and len(items[0]["idempotency_key"]) == 36
    assert items[1] == {"prompt": "b", "tag": "t", "idempotency_key": "mine"}


@respx.mock
def test_llm_tasks_cancel_and_engines() -> None:
    pages = respx.get(f"{BASE}/v1/llm/tasks").mock(side_effect=[
        httpx.Response(200, json={"tasks": [TASK], "next_cursor": "c2"}),
        httpx.Response(200, json={"tasks": [DONE], "next_cursor": None}),
    ])
    assert [t.status for t in client().llm.iter_tasks(tag="crm")] == ["queued", "completed"]
    assert pages.calls[1].request.url.params["cursor"] == "c2"
    respx.post(f"{BASE}/v1/llm/tasks/t-1/cancel").respond(200, json={**TASK, "status": "cancelled"})
    assert client().llm.cancel("t-1").status == "cancelled"
    respx.get(f"{BASE}/v1/llm/engines").respond(200, json={"engines": [
        {"engine": "chatgpt", "country": "us", "status": "available", "price_credits": 2,
         "typical_seconds": 25, "sources": True},
    ]})
    assert client().llm.engines()[0].price_credits == 2


@respx.mock
def test_account_balance_and_ledger() -> None:
    respx.get(f"{BASE}/v1/account/balance").respond(200, json={
        "paid": 0, "reserved": 4, "monthly_allowance": 100000, "month_used": 1148, "available": 98852,
        "month_renews_at": "2027-01-01T00:00:00Z",
    })
    assert client().account.balance().available == 98852
    line = {"id": "l-1", "kind": "capture", "delta": -2, "credits_used": 2, "plan": None, "amount": None,
            "currency": None, "product": "llm", "sku": "chatgpt", "ref": "t-1", "created_at": "2026-12-10T10:00:00Z"}
    route = respx.get(f"{BASE}/v1/account/ledger").respond(200, json={"lines": [line], "next_cursor": None})
    assert [x.product for x in client().account.iter_ledger(product="llm")] == ["llm"]
    assert route.calls[0].request.url.params["product"] == "llm"


@respx.mock
async def test_async_llm_ask_and_balance() -> None:
    respx.post(f"{BASE}/v1/llm/chatgpt/tasks").respond(200, json=DONE)
    respx.get(f"{BASE}/v1/account/balance").respond(200, json={
        "paid": 0, "reserved": 0, "monthly_allowance": 10, "month_used": 0, "available": 10,
        "month_renews_at": "2027-01-01T00:00:00Z",
    })
    async with AsyncScrapeBeaver("test-key") as c:
        assert (await c.llm.ask("chatgpt", "best crm")).credits_charged == 2
        assert (await c.account.balance()).available == 10
