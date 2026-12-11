"""Against the real API: every method once, the errors a caller meets, and the retry guarantee.

Runs only with `pytest -m live` and SCRAPEBEAVER_API_KEY set; spends about 10 credits.
"""

from __future__ import annotations

import asyncio
import os
import uuid
from collections.abc import Iterator
from urllib.parse import urlsplit

import pytest

import scrapebeaver
from scrapebeaver import AsyncScrapeBeaver, ScrapeBeaver
from scrapebeaver.models import LightSearchResponse

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (os.environ.get("SCRAPEBEAVER_API_KEY") or os.environ.get("SCRAPEBEAVER_KEY")),
        reason="needs SCRAPEBEAVER_API_KEY",
    ),
]


@pytest.fixture(scope="module")
def client() -> Iterator[ScrapeBeaver]:
    with ScrapeBeaver() as c:
        yield c


@pytest.fixture(scope="module")
def page(client: ScrapeBeaver) -> LightSearchResponse:
    """One search shared by the tests that only read it."""
    return client.search("best crm software", country="US", locale="en")


def is_web_address(link: str) -> bool:
    parts = urlsplit(link)
    return parts.scheme in ("http", "https") and bool(parts.netloc)


# --- free -------------------------------------------------------------------------------------


def test_limits_and_usage(client: ScrapeBeaver) -> None:
    limits = client.limits()
    usage = client.usage(since="24h")
    assert isinstance(limits.enforced, bool)
    assert usage.searches >= 0 and usage.period


def test_usage_reaches_back_24_hours_only(client: ScrapeBeaver) -> None:
    with pytest.raises(scrapebeaver.InvalidRequestError):
        client.usage(since="7d")


def test_usage_export_pages_and_iterates(client: ScrapeBeaver, page: LightSearchResponse) -> None:
    # `page` and a second search make sure there are searches in the last 24 hours to export.
    client.search("crm for startups", country="US")
    first = client.usage_export(since="24h", limit=1)
    assert len(first.searches) == 1 and first.next_cursor
    rows = []
    for row in client.iter_usage(since="24h", page_size=1):
        rows.append(row)
        if len(rows) == 2:  # crosses a page boundary
            break
    assert len(rows) == 2 and all(r.query and r.requested_at for r in rows)


# --- Google Search ----------------------------------------------------------------------------


def test_search_is_typed_and_its_links_are_addresses(page: LightSearchResponse) -> None:
    assert page.search_metadata.id and page.search_metadata.status == "Success"
    assert page.organic_success, page.search_metadata.verdict
    for result in page.organic_results:
        assert result.position >= 1 and result.title
        assert is_web_address(result.link)
        # Either the site's address, or Google's /goto wrapper that `resolve` turns into it.
        host, path = urlsplit(result.link).netloc, urlsplit(result.link).path
        assert host not in ("www.google.com", "google.com") or path == "/goto", result.link


def test_next_page(client: ScrapeBeaver, page: LightSearchResponse) -> None:
    assert page.pagination.next_start
    page2 = client.search("best crm software", country="US", locale="en", start=page.pagination.next_start)
    assert page2.organic_success
    assert page2.pagination.current == 2
    assert {r.link for r in page2.organic_results}.isdisjoint({r.link for r in page.organic_results})


def test_several_pages_in_one_call(client: ScrapeBeaver) -> None:
    both = client.search("python asyncio tutorial", country="US", pages=2)
    assert both.pages and len(both.pages) == 2


def test_the_same_request_id_is_answered_from_storage(client: ScrapeBeaver) -> None:
    rid = str(uuid.uuid4())
    first = client.search("scrapebeaver sdk", country="US", request_id=rid)
    again = client.search("scrapebeaver sdk", country="US", request_id=rid)
    assert again.search_metadata.id == first.search_metadata.id
    assert [r.link for r in again.organic_results] == [r.link for r in first.organic_results]


def test_search_html(client: ScrapeBeaver) -> None:
    html_page = client.search_html("weather london", country="GB")
    assert "<html" in html_page.html.lower()
    assert html_page.search_id


def test_resolve_answers_for_a_search(client: ScrapeBeaver, page: LightSearchResponse) -> None:
    resolved = client.resolve(page)
    assert resolved.id == page.search_metadata.id
    assert resolved.status


# --- other Google tabs ------------------------------------------------------------------------


def test_news(client: ScrapeBeaver) -> None:
    news = client.news("electric cars", country="US", time_range="week")
    assert news.news_results
    assert all(is_web_address(a.link) for a in news.news_results)


def test_images(client: ScrapeBeaver) -> None:
    images = client.images("red panda", country="US")
    assert len(images.image_results) > 10


def test_videos(client: ScrapeBeaver) -> None:
    videos = client.videos("how to make sourdough", country="US")
    assert videos.video_results
    assert all(is_web_address(v.link) for v in videos.video_results)


def test_ai_overview_endpoint(client: ScrapeBeaver) -> None:
    answer = client.ai_overview("how do heat pumps work", country="US")
    assert answer.search_metadata.id
    if answer.ai_overview:
        assert answer.ai_overview.text


# --- errors -----------------------------------------------------------------------------------


def test_a_wrong_key_is_an_authentication_error() -> None:
    with ScrapeBeaver("psk_not_a_real_key") as c, pytest.raises(scrapebeaver.AuthenticationError) as e:
        c.limits()
    assert e.value.status == 401


def test_an_invalid_request_is_rejected_with_its_reasons(client: ScrapeBeaver) -> None:
    with pytest.raises(scrapebeaver.InvalidRequestError) as e:
        client.search("coffee", num=10_000)
    assert e.value.status == 422


def test_a_timeout_is_an_api_timeout_error() -> None:
    with ScrapeBeaver(timeout=0.001, max_retries=0) as c, pytest.raises(scrapebeaver.APITimeoutError):
        c.limits()


def test_an_unreachable_host_is_a_connection_error() -> None:
    with (
        ScrapeBeaver(base_url="https://127.0.0.1:9", max_retries=1) as c,
        pytest.raises(scrapebeaver.APIConnectionError),
    ):
        c.limits()


# --- async ------------------------------------------------------------------------------------


async def test_async_client_runs_calls_at_once() -> None:
    async with AsyncScrapeBeaver() as c:
        limits, usage = await asyncio.gather(c.limits(), c.usage())
        news = await c.news("technology", country="US")
    assert isinstance(limits.enforced, bool) and usage.searches >= 0
    assert news.news_results


def test_resolve_reads_the_links_again(client: ScrapeBeaver, page: LightSearchResponse) -> None:
    queued = client.resolve(page)
    again = client.resolved(page)
    assert again.id == queued.id == page.search_metadata.id
    assert again.status in ("complete", "pending", "not_requested")


# LLM answers: about 4 credits (one ChatGPT answer, one Gemini task cancelled or answered)


def test_llm_engines_and_limits(client: ScrapeBeaver) -> None:
    engines = {e.engine for e in client.llm.engines()}
    assert {"chatgpt", "gemini"} <= engines
    limits = client.llm.limits()
    assert limits.bulk_max_items >= 1 and limits.wait_max_seconds >= 30


def test_llm_ask_returns_the_answer_with_sources(client: ScrapeBeaver) -> None:
    task = client.llm.ask("chatgpt", "Name three popular CRM tools for small businesses.", tag="sdk-live")
    assert task.status == "completed", (task.status, task.outcome, task.error)
    assert task.answer and task.answer.text and task.credits_charged > 0
    assert client.llm.get(task).id == task.id
    found = client.llm.tasks(tag="sdk-live", limit=5)
    assert any(t.id == task.id for t in found.tasks)


def test_llm_create_then_cancel_charges_nothing(client: ScrapeBeaver) -> None:
    key = str(uuid.uuid4())
    task = client.llm.create("gemini", "What is the capital of France?", idempotency_key=key)
    same = client.llm.create("gemini", "What is the capital of France?", idempotency_key=key)
    assert same.id == task.id
    try:
        cancelled = client.llm.cancel(task)
        assert cancelled.status == "cancelled" and cancelled.credits_charged == 0
    except scrapebeaver.ConflictError:
        assert client.llm.get(task).status not in ("queued", "running")  # it finished first


def test_llm_unknown_engine_is_an_invalid_request(client: ScrapeBeaver) -> None:
    with pytest.raises(scrapebeaver.InvalidRequestError) as e:
        client.llm.create("no-such-engine", "hi")
    assert e.value.code


def test_llm_usage(client: ScrapeBeaver) -> None:
    usage = client.llm.usage(since="7d")
    assert usage is not None
    export = client.llm.usage_export(since="7d", limit=2)
    assert len(export.tasks) <= 2


# Account: free


def test_account_balance_and_ledger(client: ScrapeBeaver) -> None:
    balance = client.account.balance()
    assert balance.available >= 0 and balance.monthly_allowance >= 0
    ledger = client.account.ledger(limit=3)
    assert len(ledger.lines) <= 3
