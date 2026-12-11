# Generated from openapi/openapi.json by scripts/generate.sh. Do not edit by hand.

from __future__ import annotations

from typing import Any, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, RootModel


class AdResponse(BaseModel):
    """
    A paid placement. Present only on the full tier: `curl` is served an empty ads container.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    position: int = Field(..., title='Position')
    block: str = Field(..., title='Block')
    title: str = Field(..., title='Title')
    link: str = Field(..., title='Link')
    displayed_link: str | None = Field(default=None, title='Displayed Link')
    description: str | None = Field(default=None, title='Description')
    price: str | None = Field(default=None, title='Price')
    rating: float | None = Field(default=None, title='Rating')
    review_count: int | None = Field(default=None, title='Review Count')


class Country(RootModel[str]):
    root: str = Field(..., max_length=2, min_length=2, title='Country')


class Locale(RootModel[str]):
    root: str = Field(..., max_length=35, min_length=2, title='Locale')
    """
    The page's language (`hl`). Google writes overviews in some languages and countries only.
    """


class Uule(RootModel[str]):
    root: str = Field(..., max_length=512, title='Uule')
    """
    Ask as if from this place: a Google UULE, as on `/v1/search/light`.
    """


class MaxAttempts(RootModel[int]):
    root: int = Field(..., ge=1, le=20, title='Max Attempts')


class RequestId(RootModel[str]):
    root: str = Field(..., max_length=128, min_length=1, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one, or after another endpoint answered it, it is refused with 409.
    """


class AiOverviewRequest(BaseModel):
    """
    What `/v1/search/ai-overview` takes: a query, and where it is asked from.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    query: str = Field(..., max_length=500, min_length=1, title='Query')
    """
    What to ask Google.
    """
    country: Country | None = Field(default=None, title='Country')
    locale: Locale | None = Field(default=None, title='Locale')
    """
    The page's language (`hl`). Google writes overviews in some languages and countries only.
    """
    uule: Uule | None = Field(default=None, title='Uule')
    """
    Ask as if from this place: a Google UULE, as on `/v1/search/light`.
    """
    max_attempts: MaxAttempts | None = Field(default=None, title='Max Attempts')
    request_id: RequestId | None = Field(default=None, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one, or after another endpoint answered it, it is refused with 409.
    """


class AiSourceResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    title: str = Field(..., title='Title')
    """
    The source page's title, as Google's source card shows it.
    """
    link: str = Field(..., title='Link')
    """
    Where the card leads, resolved like a result's `link`.
    """
    redirect_link: str | None = Field(default=None, title='Redirect Link')
    """
    Google's own wrapper, present when `link` was resolved past it.
    """


class BalanceResponse(BaseModel):
    """
    Credits now (design §3, new): what is left, what is held, and what can be reserved.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    paid: int = Field(..., title='Paid')
    """
    Paid credits left, not counting reserved ones; below zero after a refund.
    """
    reserved: int = Field(..., title='Reserved')
    """
    Held for work that has not finished.
    """
    monthly_allowance: int | None = Field(..., title='Monthly Allowance')
    """
    Credits a UTC month on the free plan; null for none.
    """
    month_used: int = Field(..., title='Month Used')
    """
    Credits reserved or spent this UTC month, paid ones included.
    """
    available: int | None = Field(..., title='Available')
    """
    The largest reservation that fits now; null for an account with no cap.
    """
    month_renews_at: AwareDatetime = Field(..., title='Month Renews At')


class ConcurrencyNow(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    limit: int = Field(..., title='Limit')
    """
    Searches the client may have in flight on this tier.
    """
    in_flight: int | None = Field(..., title='In Flight')
    """
    Searches counted against it right now. Null unless limits are enforced.
    """


class Figures(BaseModel):
    """
    What was used over a period. A search is one request to a search endpoint (`/v1/search/light`,
    `/v1/search`), however many attempts it took; a repeated `request_id` and a request refused at
    the door are not searches.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    searches: int = Field(..., title='Searches')
    """
    Searches made.
    """
    succeeded: int = Field(..., title='Succeeded')
    """
    Searches that returned a page of results.
    """
    failed: int = Field(..., title='Failed')
    """
    Searches that returned no results: CAPTCHA, no profile, timeout.
    """
    success_rate: float | None = Field(..., title='Success Rate')
    """
    succeeded / searches, 0 to 1; null without searches.
    """
    credits: int | None = Field(default=0, title='Credits')
    """
    Credits those searches cost: each one that succeeded, its endpoint's number.
    """
    attempts: int = Field(..., title='Attempts')
    """
    Physical attempts behind those searches, retries included.
    """
    bandwidth_bytes: int = Field(..., title='Bandwidth Bytes')
    """
    Bytes received from Google for them.
    """


class ImageItem(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    position: int = Field(..., title='Position')
    """
    The image's place on the page, from 1.
    """
    title: str = Field(..., title='Title')
    link: str = Field(..., title='Link')
    """
    The page the image is on.
    """
    source: str | None = Field(default=None, title='Source')
    """
    The site, as Google names it under the image.
    """
    image: str | None = Field(default=None, title='Image')
    """
    The image itself, at its site.
    """
    image_width: int | None = Field(default=None, title='Image Width')
    image_height: int | None = Field(default=None, title='Image Height')
    thumbnail: str | None = Field(default=None, title='Thumbnail')
    """
    Google's small copy of the image.
    """
    thumbnail_width: int | None = Field(default=None, title='Thumbnail Width')
    thumbnail_height: int | None = Field(default=None, title='Thumbnail Height')


class ImagesParameters(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    engine: str | None = Field(default='google_images', title='Engine')
    q: str = Field(..., title='Q')
    gl: str | None = Field(default=None, title='Gl')
    hl: str | None = Field(default=None, title='Hl')
    time_range: str | None = Field(default=None, title='Time Range')
    """
    The time window, when the request asked for one.
    """
    safe: str | None = Field(default=None, title='Safe')
    """
    The safe-search level, when the request asked for one.
    """


class Country1(RootModel[str]):
    root: str = Field(..., max_length=2, min_length=2, title='Country')
    """
    The country the results are for (`gl`), two letters.
    """


class Locale1(RootModel[str]):
    root: str = Field(..., max_length=35, min_length=2, title='Locale')
    """
    The page's language (`hl`).
    """


class MaxAttempts1(RootModel[int]):
    root: int = Field(..., ge=1, le=20, title='Max Attempts')
    """
    How many times Google is asked at most, each through another session.
    """


class RequestId1(RootModel[str]):
    root: str = Field(..., max_length=128, min_length=1, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another query, another parameter, another endpoint) it is refused with 409. Use a new one for every page.
    """


class ImagesSearchRequest(BaseModel):
    """
    What a caller may ask of Google Images. The tab's first page, about a hundred images: it has no `start`,
    since Google loads what follows as a browser scrolls, and not by an address.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    query: str = Field(..., max_length=500, min_length=1, title='Query')
    """
    What to look for.
    """
    country: Country1 | None = Field(default=None, title='Country')
    """
    The country the results are for (`gl`), two letters.
    """
    locale: Locale1 | None = Field(default=None, title='Locale')
    """
    The page's language (`hl`).
    """
    time_range: Literal['day', 'week', 'month', 'year'] | None = Field(
        default=None, title='Time Range'
    )
    """
    Only results from the past day, week, month or year. Omitted: any time.
    """
    safe: Literal['off', 'moderate', 'strict'] | None = Field(
        default=None, title='Safe'
    )
    """
    Safe search. Omitted or `off`: unfiltered.
    """
    format: Literal['json', 'html', 'both'] | None = Field(
        default='json', title='Format'
    )
    """
    What an answered request returns. `json`: the results. `html`: Google's page itself as `text/html`, with the request's id and verdict in the `X-Search-Id` and `X-Verdict` headers. `both`: the results with the page added as `html`. The page comes only with the request that asked Google: it is not stored, so a repeated `request_id` is answered without it (`both`) or refused with 409 (`html`).
    """
    max_attempts: MaxAttempts1 | None = Field(default=None, title='Max Attempts')
    """
    How many times Google is asked at most, each through another session.
    """
    request_id: RequestId1 | None = Field(default=None, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another query, another parameter, another endpoint) it is refused with 409. Use a new one for every page.
    """


class KeyFigures(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    searches: int = Field(..., title='Searches')
    """
    Searches made.
    """
    succeeded: int = Field(..., title='Succeeded')
    """
    Searches that returned a page of results.
    """
    failed: int = Field(..., title='Failed')
    """
    Searches that returned no results: CAPTCHA, no profile, timeout.
    """
    success_rate: float | None = Field(..., title='Success Rate')
    """
    succeeded / searches, 0 to 1; null without searches.
    """
    credits: int | None = Field(default=0, title='Credits')
    """
    Credits those searches cost: each one that succeeded, its endpoint's number.
    """
    attempts: int = Field(..., title='Attempts')
    """
    Physical attempts behind those searches, retries included.
    """
    bandwidth_bytes: int = Field(..., title='Bandwidth Bytes')
    """
    Bytes received from Google for them.
    """
    prefix: str = Field(..., title='Prefix')
    """
    The key's first characters, as `keys list` shows them.
    """
    label: str = Field(..., title='Label')
    """
    The key's label, given when it was issued.
    """


class KnowledgeGraphResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    title: str | None = Field(default=None, title='Title')
    subtitle: str | None = Field(default=None, title='Subtitle')
    rating: float | None = Field(default=None, title='Rating')
    review_count: int | None = Field(default=None, title='Review Count')
    description: str | None = Field(default=None, title='Description')


class LedgerLineResponse(BaseModel):
    """
    One change of the account's credits: a paid period, a refund, an operator's grant, a charge.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., title='Id')
    kind: Literal[
        'plan_period', 'refund', 'manual', 'opening', 'capture', 'capture_reversed'
    ] = Field(..., title='Kind')
    delta: int = Field(..., title='Delta')
    """
    Change of paid credits.
    """
    credits_used: int | None = Field(..., title='Credits Used')
    """
    A capture: what the work cost, free credits included.
    """
    plan: str | None = Field(..., title='Plan')
    amount: str | None = Field(..., title='Amount')
    """
    Money paid or returned, VAT included (plan_period, refund).
    """
    currency: str | None = Field(..., title='Currency')
    product: str | None = Field(..., title='Product')
    sku: str | None = Field(..., title='Sku')
    ref: str | None = Field(..., title='Ref')
    """
    The product's id for the work, e.g. an LLM task id.
    """
    created_at: AwareDatetime = Field(..., title='Created At')


class LedgerResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    lines: list[LedgerLineResponse] = Field(..., title='Lines')
    next_cursor: str | None = Field(..., title='Next Cursor')


class Query(RootModel[str]):
    root: str = Field(..., max_length=500, min_length=1, title='Query')
    """
    What to search for. Or `url`.
    """


class Url(RootModel[str]):
    root: str = Field(
        ...,
        examples=[
            'https://www.google.com/search?q=coffee+grinder&hl=ja&gl=jp&start=10'
        ],
        max_length=2048,
        title='Url',
    )
    """
    Your own Google results URL, fetched as given (on its host's `www.`), instead of `query`: https, a Google host, the path `/search`, a `q`, and the full results page (no `tbm`, no `udm` but 0). `start` and `uule` in it follow the rules of the fields. Not together with `query`, `country`, `locale`, `num`, `start`, `safe`, `time_range` or `uule`: the URL carries them.
    """


class Country2(RootModel[str]):
    root: str = Field(..., max_length=2, min_length=2, title='Country')


class Locale2(RootModel[str]):
    root: str = Field(..., max_length=35, min_length=2, title='Locale')


class Uule1(RootModel[str]):
    root: str = Field(
        ...,
        examples=['w+CAIQICIaQXVzdGluLFRleGFzLFVuaXRlZCBTdGF0ZXM'],
        max_length=512,
        title='Uule',
    )
    """
    Search as if from this place: a Google UULE that names it (`w+CAIQICI…`: a postal code, a city, a state). Results, local ones above all, are Google's for that place, whatever address the request leaves from. A UULE of coordinates (`a+…`) is refused with 422: Google keeps a device location with the session. On `/v1/search/light` only; `/v1/search` refuses `uule` with 422.
    """


class Num(RootModel[int]):
    root: int = Field(..., ge=1, le=100, title='Num')
    """
    Passed to Google as it is. Google decides the page size and returns about ten results.
    """


class Start(RootModel[int]):
    root: int = Field(..., ge=0, le=190, multiple_of=10, title='Start')
    """
    Offset of the first result: 0 or omitted is the first page, 10 the second, up to 190 (page 20). Each page is a request of its own; the answer's `pagination.next_start` is the value for the next one.
    """


class MaxAttempts2(RootModel[int]):
    root: int = Field(..., ge=1, le=20, title='Max Attempts')


class RequestId2(RootModel[str]):
    root: str = Field(..., max_length=128, min_length=1, title='Request Id')
    """
    Your id for this request. Sent again for the same search it is answered from what is stored; sent again for a different one (another `start`, `query`, `url`, `country`, `locale`, `device`, `num`, `safe`, `time_range` or `uule`) it is refused with 409. Use a new one for every page.
    """


class LightSearchRequest(BaseModel):
    """
    What `/v1/search/light` takes: the shared body, and several pages of a search in one call.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    query: Query | None = Field(default=None, title='Query')
    """
    What to search for. Or `url`.
    """
    url: Url | None = Field(
        default=None,
        examples=[
            'https://www.google.com/search?q=coffee+grinder&hl=ja&gl=jp&start=10'
        ],
        title='Url',
    )
    """
    Your own Google results URL, fetched as given (on its host's `www.`), instead of `query`: https, a Google host, the path `/search`, a `q`, and the full results page (no `tbm`, no `udm` but 0). `start` and `uule` in it follow the rules of the fields. Not together with `query`, `country`, `locale`, `num`, `start`, `safe`, `time_range` or `uule`: the URL carries them.
    """
    engine: str | None = Field(default='google', title='Engine')
    country: Country2 | None = Field(default=None, title='Country')
    locale: Locale2 | None = Field(default=None, title='Locale')
    device: Literal['desktop', 'mobile', 'iphone', 'ipad'] | None = Field(
        default=None, title='Device'
    )
    """
    `mobile`: the page Google serves an Android phone; `iphone` and `ipad`: the page Safari on an iPhone or an iPad gets. On `/v1/search/light` only; `/v1/search` refuses them with 422. Omitted or `desktop`: the desktop page. Pages 2 and on follow the same device's page 1.
    """
    safe: Literal['off', 'moderate', 'strict'] | None = Field(
        default=None, title='Safe'
    )
    """
    Safe search. Omitted or `off`: unfiltered. Google has one filter, so `moderate` and `strict` both turn it on.
    """
    time_range: Literal['day', 'week', 'month', 'year'] | None = Field(
        default=None, title='Time Range'
    )
    """
    Only results from the past day, week, month or year. Omitted: any time.
    """
    uule: Uule1 | None = Field(
        default=None,
        examples=['w+CAIQICIaQXVzdGluLFRleGFzLFVuaXRlZCBTdGF0ZXM'],
        title='Uule',
    )
    """
    Search as if from this place: a Google UULE that names it (`w+CAIQICI…`: a postal code, a city, a state). Results, local ones above all, are Google's for that place, whatever address the request leaves from. A UULE of coordinates (`a+…`) is refused with 422: Google keeps a device location with the session. On `/v1/search/light` only; `/v1/search` refuses `uule` with 422.
    """
    num: Num | None = Field(default=None, title='Num')
    """
    Passed to Google as it is. Google decides the page size and returns about ten results.
    """
    start: Start | None = Field(default=None, title='Start')
    """
    Offset of the first result: 0 or omitted is the first page, 10 the second, up to 190 (page 20). Each page is a request of its own; the answer's `pagination.next_start` is the value for the next one.
    """
    format: Literal['json', 'html', 'both'] | None = Field(
        default='json', title='Format'
    )
    """
    What an answered search returns. `json`: the parsed results. `html`: the page itself as `text/html`, with the search's id (`search_metadata.id`), its verdict and its count of asks in the `X-Search-Id`, `X-Verdict` and `X-Attempts` headers. `both`: the results with the page added as `html`. The page comes only with the request that searched: it is not stored, so a repeated `request_id` is answered without it (`both`) or refused with 409 (`html`).
    """
    ai_overview: bool | None = Field(default=False, title='Ai Overview')
    """
    Also get the AI Overview where Google loads it after the page. An overview that is in the page is always returned, with its sources, and costs nothing. Where Google loads it afterwards, this asks for it too, which can add a few seconds; a search whose overview cannot be had still returns its results. First page only. On `/v1/search/light` only; `/v1/search` refuses it with 422. Not with `format: "html"`, whose answer is the page itself.
    """
    max_attempts: MaxAttempts2 | None = Field(default=None, title='Max Attempts')
    request_id: RequestId2 | None = Field(default=None, title='Request Id')
    """
    Your id for this request. Sent again for the same search it is answered from what is stored; sent again for a different one (another `start`, `query`, `url`, `country`, `locale`, `device`, `num`, `safe`, `time_range` or `uule`) it is refused with 409. Use a new one for every page.
    """
    pages: int | None = Field(default=1, ge=1, le=10, title='Pages')
    """
    Pages 1..`pages` in one call, asked one after another, each through the Google session (cookies and exit) that served the page before it and by that page's own next-page link, so the pages are one set of results. A page asked by a separate call reaches the same session only while it is held for it (10 s). The call stops at the first page that does not come back, and starts no page past 12 s, answering with the pages it has: in `pages`, with `pages_stopped` saying why fewer came. Each page is a search of its own: its own `search_metadata.id`, counted as one. From page 1 (no `start`), not with `url`, and with `format` `json` or `both`. With `request_id`, page n is stored under `<request_id>:p<n>`.
    """


class LimitRefused(BaseModel):
    """
    A `429`: which of the client's limits the request met, and when to send it again.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    detail: str = Field(..., title='Detail')
    limit: Literal['concurrency', 'rate', 'monthly'] = Field(..., title='Limit')
    """
    `concurrency`: too many searches in flight. `rate`: too many started per minute. `monthly`: the plan's searches this month are used; `retry_after` runs to the next month.
    """
    allowed: int = Field(..., title='Allowed')
    """
    The limit's value: searches in flight, searches started per minute, or searches a month.
    """
    retry_after: int = Field(..., title='Retry After')
    """
    Seconds to wait; the same number as the `Retry-After` header.
    """


class LlmAnswer(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    markdown: str = Field(..., title='Markdown')
    text: str = Field(..., title='Text')
    model: str | None = Field(..., title='Model')
    web_search: bool | None = Field(..., title='Web Search')


class Tag(RootModel[str]):
    root: str = Field(..., max_length=255, title='Tag')


class IdempotencyKey(RootModel[str]):
    root: str = Field(..., max_length=200, min_length=1, title='Idempotency Key')


class LlmBulkItem(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    prompt: str = Field(..., max_length=4000, min_length=1, title='Prompt')
    tag: Tag | None = Field(default=None, title='Tag')
    idempotency_key: IdempotencyKey | None = Field(
        default=None, title='Idempotency Key'
    )


class LlmBulkRequest(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    items: list[LlmBulkItem] = Field(..., max_length=500, min_length=1, title='Items')
    deadline_seconds: int | None = Field(
        default=86400, ge=60, le=86400, title='Deadline Seconds'
    )


class LlmConcurrency(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    limit: int = Field(..., title='Limit')
    """
    Unfinished (queued or running) tasks the account may have.
    """
    in_flight: int = Field(..., title='In Flight')
    """
    Unfinished tasks it has now.
    """


class LlmEngineAvailability(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    engine: str = Field(..., title='Engine')
    country: str = Field(..., title='Country')
    status: Literal['available', 'degraded', 'unavailable'] = Field(..., title='Status')
    price_credits: int = Field(..., title='Price Credits')
    typical_seconds: int = Field(..., title='Typical Seconds')
    sources: bool = Field(..., title='Sources')


class LlmEngineList(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    engines: list[LlmEngineAvailability] = Field(..., title='Engines')


class LlmEngineUsage(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    tasks: int = Field(..., title='Tasks')
    """
    Tasks created in the period.
    """
    answers: int = Field(..., title='Answers')
    """
    Completed with an answer.
    """
    failed: int = Field(..., title='Failed')
    """
    Failed or expired.
    """
    cancelled: int = Field(..., title='Cancelled')
    in_progress: int = Field(..., title='In Progress')
    """
    Queued or running.
    """
    queued: int = Field(..., title='Queued')
    running: int = Field(..., title='Running')
    credits: int = Field(..., title='Credits')
    """
    Credits charged for them.
    """
    engine: str = Field(..., title='Engine')


class LlmKeyUsage(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    tasks: int = Field(..., title='Tasks')
    """
    Tasks created in the period.
    """
    answers: int = Field(..., title='Answers')
    """
    Completed with an answer.
    """
    failed: int = Field(..., title='Failed')
    """
    Failed or expired.
    """
    cancelled: int = Field(..., title='Cancelled')
    in_progress: int = Field(..., title='In Progress')
    """
    Queued or running.
    """
    queued: int = Field(..., title='Queued')
    running: int = Field(..., title='Running')
    credits: int = Field(..., title='Credits')
    """
    Credits charged for them.
    """
    key_id: str = Field(..., title='Key Id')


class LlmParallel(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    limit: int = Field(..., title='Limit')
    """
    Tasks of the account that run at once; the others wait in the queue.
    """
    running: int = Field(..., title='Running')
    """
    Tasks running now.
    """


class LlmRate(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    limit: int = Field(..., title='Limit')
    """
    Tasks the account may submit in any 60 s.
    """
    used: int = Field(..., title='Used')
    """
    Tasks it submitted in the last 60 s.
    """


class LlmReceipt(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    captured_at: AwareDatetime = Field(..., title='Captured At')
    exit_country: str = Field(..., title='Exit Country')
    exit_type: Literal['isp', 'residential', 'mobile'] = Field(..., title='Exit Type')
    attempts: int = Field(..., title='Attempts')
    retries: list[Literal['in_chat', 'new_session']] = Field(..., title='Retries')
    session_question: int = Field(..., title='Session Question')
    driver: str = Field(..., title='Driver')
    evidence_sha256: str | None = Field(..., title='Evidence Sha256')
    evidence_expires_at: AwareDatetime | None = Field(..., title='Evidence Expires At')


class LlmSource(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    position: int = Field(..., title='Position')
    url: str = Field(..., title='Url')
    title: str | None = Field(..., title='Title')
    domain: str = Field(..., title='Domain')
    cited: bool = Field(..., title='Cited')


class LlmSpread(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    median: float | None = Field(..., title='Median')
    p95: float | None = Field(..., title='P95')


class LlmTaskError(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    code: str = Field(..., title='Code')
    message: str = Field(..., title='Message')
    retryable: bool = Field(..., title='Retryable')


class LlmTaskRequest(BaseModel):
    """
    No `country` yet: every task is asked from the engine's one country (EnginePolicy.country). An optional
    field can be added later without breaking anyone; sending one now is refused (extra fields are).
    """

    model_config = ConfigDict(
        extra='allow',
    )
    prompt: str = Field(..., max_length=4000, min_length=1, title='Prompt')
    tag: Tag | None = Field(default=None, title='Tag')
    wait_seconds: int | None = Field(default=0, ge=0, le=90, title='Wait Seconds')
    deadline_seconds: int | None = Field(
        default=86400, ge=60, le=86400, title='Deadline Seconds'
    )


class LlmTiming(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    answer_seconds: LlmSpread
    """
    Creation to answer, over the completed tasks.
    """
    queue_seconds: LlmSpread
    """
    Creation to a worker's first claim, over the tasks claimed.
    """


class LlmUsagePeriod(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    from_: AwareDatetime = Field(..., alias='from', title='From')
    to: AwareDatetime = Field(..., title='To')
    seconds: int = Field(..., title='Seconds')


class LlmUsageResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    tasks: int = Field(..., title='Tasks')
    """
    Tasks created in the period.
    """
    answers: int = Field(..., title='Answers')
    """
    Completed with an answer.
    """
    failed: int = Field(..., title='Failed')
    """
    Failed or expired.
    """
    cancelled: int = Field(..., title='Cancelled')
    in_progress: int = Field(..., title='In Progress')
    """
    Queued or running.
    """
    queued: int = Field(..., title='Queued')
    running: int = Field(..., title='Running')
    credits: int = Field(..., title='Credits')
    """
    Credits charged for them.
    """
    period: LlmUsagePeriod
    success_rate: float | None = Field(..., title='Success Rate')
    """
    answers / (answers + failed); null with neither.
    """
    timing: LlmTiming
    engines: list[LlmEngineUsage] = Field(..., title='Engines')
    keys: list[LlmKeyUsage] = Field(..., title='Keys')


class LlmUsageTask(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., title='Id')
    engine: str = Field(..., title='Engine')
    country: str = Field(..., title='Country')
    tag: str | None = Field(..., title='Tag')
    key_id: str = Field(..., title='Key Id')
    prompt: str = Field(..., title='Prompt')
    status: Literal[
        'queued', 'running', 'completed', 'failed', 'expired', 'cancelled'
    ] = Field(..., title='Status')
    outcome: str | None = Field(..., title='Outcome')
    error_code: str | None = Field(..., title='Error Code')
    credits_charged: int = Field(..., title='Credits Charged')
    created_at: AwareDatetime = Field(..., title='Created At')
    started_at: AwareDatetime | None = Field(..., title='Started At')
    """
    A worker's first claim.
    """
    completed_at: AwareDatetime | None = Field(..., title='Completed At')
    deadline_at: AwareDatetime = Field(..., title='Deadline At')
    attempts: int = Field(..., title='Attempts')
    queue_seconds: float | None = Field(..., title='Queue Seconds')
    """
    Creation to the first claim; to now while queued.
    """
    run_seconds: float | None = Field(..., title='Run Seconds')
    """
    First claim to the end; to now while not finished.
    """
    total_seconds: float | None = Field(..., title='Total Seconds')
    """
    Creation to the end; null until finished.
    """


class LocalResultResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    title: str = Field(..., title='Title')
    rating: float | None = Field(default=None, title='Rating')
    review_count: int | None = Field(default=None, title='Review Count')
    price_level: str | None = Field(default=None, title='Price Level')
    category: str | None = Field(default=None, title='Category')
    address: str | None = Field(default=None, title='Address')
    hours: str | None = Field(default=None, title='Hours')


class NewsMetadata(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., title='Id')
    """
    The service's id of this request.
    """
    status: str = Field(..., title='Status')
    """
    `Success` or `Failed`.
    """
    verdict: str = Field(..., title='Verdict')
    """
    `ok`: articles. Anything else comes with status 502 and says what stood in the page's place; `empty` is a results page with no article read from it, which is also what a query Google has no news for ends as.
    """
    total_time_taken: float = Field(..., title='Total Time Taken')
    """
    Seconds the request took, as the request that asked Google ran.
    """


class NewsPagination(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    current: int = Field(..., title='Current')
    """
    The page this is, from 1.
    """
    next_start: int | None = Field(default=None, title='Next Start')
    """
    The `start` of the next page; absent when this page was not a full one.
    """


class NewsParameters(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    engine: str | None = Field(default='google_news', title='Engine')
    q: str = Field(..., title='Q')
    gl: str | None = Field(default=None, title='Gl')
    hl: str | None = Field(default=None, title='Hl')
    time_range: str | None = Field(default=None, title='Time Range')
    """
    The time window, when the request asked for one.
    """
    safe: str | None = Field(default=None, title='Safe')
    """
    The safe-search level, when the request asked for one.
    """
    start: int | None = Field(default=0, title='Start')
    """
    The offset the page was asked for: 0 is the first page.
    """


class NewsResult(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    position: int = Field(..., title='Position')
    """
    The article's place on the page, from 1.
    """
    title: str = Field(..., title='Title')
    link: str = Field(..., title='Link')
    """
    Where the article is. Google gives a link of its own that leads there; it is followed for you, and where that could not be done in time this is Google's link, with no `redirect_link`.
    """
    redirect_link: str | None = Field(default=None, title='Redirect Link')
    """
    Google's own link, once `link` is where it leads.
    """
    source: str | None = Field(default=None, title='Source')
    """
    The publisher, as Google names it.
    """
    date: str | None = Field(default=None, title='Date')
    """
    How long ago it was published, as Google words it ("13 hours ago").
    """
    published_at: AwareDatetime | None = Field(default=None, title='Published At')
    """
    When it was published, in UTC.
    """
    snippet: str | None = Field(default=None, title='Snippet')
    """
    The article's text as the page shows it.
    """


class Country3(RootModel[str]):
    root: str = Field(..., max_length=2, min_length=2, title='Country')
    """
    The country the news is for (`gl`), as two letters.
    """


class Locale3(RootModel[str]):
    root: str = Field(..., max_length=35, min_length=2, title='Locale')
    """
    The language of the page (`hl`). An article's `date` is worded in it.
    """


class Start1(RootModel[int]):
    root: int = Field(..., ge=0, le=190, multiple_of=10, title='Start')
    """
    Offset of the first article: 0 or omitted is the first page, 10 the second. Each page is a request of its own; the answer's `pagination.next_start` is the value for the next one.
    """


class MaxAttempts3(RootModel[int]):
    root: int = Field(..., ge=1, le=20, title='Max Attempts')
    """
    How many times Google is asked at most, each through another session.
    """


class RequestId3(RootModel[str]):
    root: str = Field(..., max_length=128, min_length=1, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another `query`, `country`, `locale`, `time_range`, `safe` or `start`, or another endpoint) it is refused with 409. Use a new one for every page.
    """


class NewsSearchRequest(BaseModel):
    """
    What a caller may ask of Google News.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    query: str = Field(..., max_length=500, min_length=1, title='Query')
    """
    What to look for in the news.
    """
    country: Country3 | None = Field(default=None, title='Country')
    """
    The country the news is for (`gl`), as two letters.
    """
    locale: Locale3 | None = Field(default=None, title='Locale')
    """
    The language of the page (`hl`). An article's `date` is worded in it.
    """
    time_range: Literal['day', 'week', 'month', 'year'] | None = Field(
        default=None, title='Time Range'
    )
    """
    Only articles from the past day, week, month or year. Omitted: any time.
    """
    safe: Literal['off', 'moderate', 'strict'] | None = Field(
        default=None, title='Safe'
    )
    """
    Safe search. Omitted or `off`: unfiltered.
    """
    start: Start1 | None = Field(default=None, title='Start')
    """
    Offset of the first article: 0 or omitted is the first page, 10 the second. Each page is a request of its own; the answer's `pagination.next_start` is the value for the next one.
    """
    format: Literal['json', 'html', 'both'] | None = Field(
        default='json', title='Format'
    )
    """
    What an answered request returns. `json`: the articles. `html`: Google's page itself as `text/html`, with the request's id and verdict in the `X-Search-Id` and `X-Verdict` headers. `both`: the articles with the page added as `html`. The page comes only with the request that asked Google: it is not stored, so a repeated `request_id` is answered without it (`both`) or refused with 409 (`html`).
    """
    max_attempts: MaxAttempts3 | None = Field(default=None, title='Max Attempts')
    """
    How many times Google is asked at most, each through another session.
    """
    request_id: RequestId3 | None = Field(default=None, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another `query`, `country`, `locale`, `time_range`, `safe` or `start`, or another endpoint) it is refused with 409. Use a new one for every page.
    """


class NewsSearchResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    search_metadata: NewsMetadata
    search_parameters: NewsParameters
    news_results: list[NewsResult] = Field(..., title='News Results')
    pagination: NewsPagination
    html: str | None = Field(default=None, title='Html')
    """
    Google's page, for `format: "both"`.
    """


class OrganicResult(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    position: int = Field(..., title='Position')
    title: str = Field(..., title='Title')
    link: str = Field(..., title='Link')
    """
    Where the result leads. Still Google's /goto wrapper when it could not be resolved.
    """
    redirect_link: str | None = Field(default=None, title='Redirect Link')
    """
    Google's /goto wrapper the result was served with; equals link when unresolved.
    """
    link_status: Literal['pending'] | None = Field(default=None, title='Link Status')
    """
    `pending` when `link` is still Google's `/goto`: `POST /v1/resolve` gives its address.
    """
    displayed_link: str | None = Field(default=None, title='Displayed Link')
    snippet: str | None = Field(default=None, title='Snippet')
    snippet_highlighted_words: list[str] | None = Field(
        default=[], title='Snippet Highlighted Words'
    )
    date: str | None = Field(default=None, title='Date')
    source: str | None = Field(default=None, title='Source')


class PageMetadata(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., title='Id')
    """
    The service's id of this request.
    """
    status: str = Field(..., title='Status')
    """
    `Success` or `Failed`.
    """
    verdict: str = Field(..., title='Verdict')
    """
    `ok`: results. Anything else comes with status 502 and says what stood in the page's place; `empty` is a results page nothing was read from, which is also what a query Google has nothing for ends as.
    """
    total_time_taken: float = Field(..., title='Total Time Taken')
    """
    Seconds the request took, as the request that asked Google ran.
    """


class Pagination(BaseModel):
    """
    Which page an answer is, and how to ask for the next one.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    current: int = Field(..., title='Current')
    """
    The page number, from 1.
    """
    next_start: int | None = Field(default=None, title='Next Start')
    """
    The `start` to send for the next page. Left out after a page that did not answer and on the deepest page supported. It says where the next page would begin, not that Google has one.
    """


class PaymentRequired(BaseModel):
    """
    A `402`: the account's credits are used. Nothing was searched; it does not come back by waiting.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    detail: str = Field(..., title='Detail')
    limit: Literal['credits'] = Field(..., title='Limit')
    """
    `credits`: the paid plan's credits are used.
    """
    balance: int = Field(..., title='Balance')
    """
    Credits left: 0, or a few below it when searches that started together all ran.
    """


class ProductFigures(BaseModel):
    """
    One product's share of the period: Google Search (`google_serp`), Google News (`google_news`).
    """

    model_config = ConfigDict(
        extra='allow',
    )
    product: str = Field(..., title='Product')
    requests: int = Field(..., title='Requests')
    """
    Requests made to the product's endpoints.
    """
    succeeded: int = Field(..., title='Succeeded')
    """
    Requests that answered with results.
    """
    credits: int = Field(..., title='Credits')
    """
    Credits they cost.
    """


class RateNow(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    per_minute: int = Field(..., title='Per Minute')
    """
    Searches the client may start per minute on this tier.
    """
    burst: int = Field(..., title='Burst')
    """
    Searches that may start back to back before that pace applies.
    """
    remaining: int | None = Field(..., title='Remaining')
    """
    Searches the rate still allows right now; never above `burst`. The limit on searches in flight applies apart from it. Null unless limits are enforced.
    """


class RelatedQuestionResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    question: str = Field(..., title='Question')
    snippet: str | None = Field(default=None, title='Snippet')
    title: str | None = Field(default=None, title='Title')
    link: str | None = Field(default=None, title='Link')
    redirect_link: str | None = Field(default=None, title='Redirect Link')
    """
    Google's /goto wrapper the answer was served with; equals link when unresolved.
    """


class RelatedSearchResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    query: str = Field(..., title='Query')
    link: str | None = Field(default=None, title='Link')


class Link(RootModel[str]):
    root: str = Field(..., max_length=4096)


class Links(RootModel[list[Link]]):
    root: list[Link] = Field(..., max_length=50, min_length=1, title='Links')
    """
    At most 50 of the search's `/goto` links, each exactly as the search returned it in `link`. Without it, every link of the search that came as a `/goto`, up to 50, in the search's order.
    """


class ResolveRequest(BaseModel):
    """
    `POST /v1/resolve`: a search's /goto links, resolved once Google lets them through.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., max_length=64, min_length=1, title='Id')
    """
    The search's `search_metadata.id`.
    """
    links: Links | None = Field(default=None, title='Links')
    """
    At most 50 of the search's `/goto` links, each exactly as the search returned it in `link`. Without it, every link of the search that came as a `/goto`, up to 50, in the search's order.
    """
    wait: bool | None = Field(default=False, title='Wait')
    """
    False (the default): the call answers at once, with the links found so far, and the rest resolve in the background; read them with `GET /v1/resolve/{id}` after `retry_after`. True: the call is held until they are resolved, for 40 s at most, and then answers what is there.
    """


class ResolvedLink(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    position: int = Field(..., title='Position')
    """
    The result's position in the search.
    """
    link: str = Field(..., title='Link')
    """
    The `/goto` link as the search returned it.
    """
    url: str | None = Field(..., title='Url')
    """
    Where it leads. Null when not found: for good in a `complete` answer (Google answered with something other than a site, or the link ran out of tries), for now in a `pending` one.
    """


class Search(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    request_id: str | None = Field(..., title='Request Id')
    """
    The `request_id` the search was sent with, if any.
    """
    query: str = Field(..., title='Query')
    """
    What was searched for.
    """
    country: str = Field(..., title='Country')
    """
    The country it was searched from.
    """
    key: str | None = Field(..., title='Key')
    """
    Prefix of the key that sent it.
    """
    key_label: str | None = Field(..., title='Key Label')
    """
    Label of the key that sent it.
    """
    tier: str = Field(..., title='Tier')
    """
    The tier it was served on, as `/v1/search/limits` names it.
    """
    requested_at: AwareDatetime = Field(..., title='Requested At')
    """
    When it was received, UTC.
    """
    status: str = Field(..., title='Status')
    """
    `succeeded`, `failed`, or `running` while it is still being served.
    """
    success: bool = Field(..., title='Success')
    """
    Whether it returned a page of results.
    """
    results: int = Field(..., title='Results')
    """
    Organic results it returned.
    """
    verdict: str | None = Field(..., title='Verdict')
    """
    Why it failed, when it did: `captcha`, `route_unavailable`, ...
    """
    attempts: int = Field(..., title='Attempts')
    """
    Physical attempts it took.
    """
    duration_ms: int | None = Field(..., title='Duration Ms')
    """
    How long it took, in milliseconds.
    """
    bandwidth_bytes: int = Field(..., title='Bandwidth Bytes')
    """
    Bytes received from Google for it.
    """
    page: int = Field(..., title='Page')
    """
    The results page it asked for, from 1 (`start` 0 is page 1, 10 page 2).
    """
    gl: str | None = Field(..., title='Gl')
    """
    The country it asked Google for (`gl`), lower case; null when none was set.
    """
    hl: str | None = Field(..., title='Hl')
    """
    The language it asked Google for (`hl`); null when none was set.
    """


class SearchInformation(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    query_displayed: str | None = Field(default=None, title='Query Displayed')
    total_results: int | None = Field(default=None, title='Total Results')
    organic_results_state: str | None = Field(
        default=None, title='Organic Results State'
    )
    ai_state: str | None = Field(default=None, title='Ai State')


class SearchMetadata(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., title='Id')
    status: str = Field(..., title='Status')
    verdict: str = Field(..., title='Verdict')
    total_time_taken: float = Field(..., title='Total Time Taken')
    links_pending: int | None = Field(default=None, title='Links Pending')
    """
    How many results still lead through Google's `/goto` link: pass the search's `id` to `POST /v1/resolve` for their addresses. Absent when every result has its address.
    """
    resolve_after: int | None = Field(default=None, title='Resolve After')
    """
    Seconds after the search from which to call `POST /v1/resolve`: 0, call it at once. It asks Google for the addresses from then on and has them all in 40-75 s; `GET /v1/resolve/{id}` shows each address as it comes. Present with `links_pending`.
    """


class SearchParameters(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    engine: str = Field(..., title='Engine')
    q: str = Field(..., title='Q')
    gl: str | None = Field(default=None, title='Gl')
    hl: str | None = Field(default=None, title='Hl')
    device: str | None = Field(default=None, title='Device')
    """
    The device the page was asked as, when the request named one.
    """
    safe: str | None = Field(default=None, title='Safe')
    """
    The safe-search level, when the request asked for one.
    """
    time_range: str | None = Field(default=None, title='Time Range')
    """
    The time window, when the request asked for one.
    """
    uule: str | None = Field(default=None, title='Uule')
    """
    The place searched from, as the request named it.
    """
    start: int | None = Field(default=0, title='Start')
    """
    The offset the page was asked for: 0 is the first page.
    """
    url: str | None = Field(default=None, title='Url')
    """
    The caller's own URL the page was asked for by, when it sent one.
    """


class ServiceUnavailable(BaseModel):
    """
    A `503`. `retry_after` is there only when the process had no free search slot: nothing was started or stored.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    detail: str = Field(..., title='Detail')
    retry_after: int | None = Field(default=None, title='Retry After')
    """
    Seconds to wait before sending the same request again; the `Retry-After` header.
    """


class TabPagination(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    current: int = Field(..., title='Current')
    """
    The page this is, from 1.
    """
    next_start: int | None = Field(default=None, title='Next Start')
    """
    The `start` of the next page; absent when this page was not a full one.
    """


class TierLimitsNow(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    concurrency: ConcurrencyNow
    rate: RateNow


class UsageResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    searches: int = Field(..., title='Searches')
    """
    Searches made.
    """
    succeeded: int = Field(..., title='Succeeded')
    """
    Searches that returned a page of results.
    """
    failed: int = Field(..., title='Failed')
    """
    Searches that returned no results: CAPTCHA, no profile, timeout.
    """
    success_rate: float | None = Field(..., title='Success Rate')
    """
    succeeded / searches, 0 to 1; null without searches.
    """
    credits: int | None = Field(default=0, title='Credits')
    """
    Credits those searches cost: each one that succeeded, its endpoint's number.
    """
    attempts: int = Field(..., title='Attempts')
    """
    Physical attempts behind those searches, retries included.
    """
    bandwidth_bytes: int = Field(..., title='Bandwidth Bytes')
    """
    Bytes received from Google for them.
    """
    period: dict[str, Any] = Field(..., title='Period')
    """
    The period the figures cover, as it was resolved. A day older than the journal is kept as one total: it counts whole in the period that holds its 00:00 UTC, so a period with its edges at midnight is exact.
    """
    products: list[ProductFigures] | None = Field(default=None, title='Products')
    """
    Requests, successes and credits per product, for the days the journal still holds: an older day is kept per tier only.
    """
    tiers: dict[str, Figures] = Field(..., title='Tiers')
    """
    The same figures per tier, as `/v1/search/limits` names the tiers.
    """
    keys: list[KeyFigures] = Field(..., title='Keys')
    """
    The same figures per key of the client; an idle key has zeros.
    """


class ValidationError(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    loc: list[str | int] = Field(..., title='Location')
    msg: str = Field(..., title='Message')
    type: str = Field(..., title='Error Type')
    input: Any | None = Field(default=None, title='Input')
    ctx: dict[str, Any] | None = Field(default=None, title='Context')


class VideoItem(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    position: int = Field(..., title='Position')
    """
    The video's place on the page, from 1.
    """
    title: str = Field(..., title='Title')
    link: str = Field(..., title='Link')
    """
    Where the video is: its own address on its platform.
    """
    source: str | None = Field(default=None, title='Source')
    """
    The platform, as Google names it ("YouTube").
    """
    channel: str | None = Field(default=None, title='Channel')
    """
    Who published it there.
    """
    date: str | None = Field(default=None, title='Date')
    """
    How long ago, as Google words it ("16 hours ago").
    """
    duration: str | None = Field(default=None, title='Duration')
    """
    Its length as the page shows it ("11:10").
    """
    snippet: str | None = Field(default=None, title='Snippet')
    """
    The video's description as the page shows it.
    """
    video_id: str | None = Field(default=None, title='Video Id')
    """
    The platform's own id of the video, where given.
    """


class VideosParameters(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    engine: str | None = Field(default='google_videos', title='Engine')
    q: str = Field(..., title='Q')
    gl: str | None = Field(default=None, title='Gl')
    hl: str | None = Field(default=None, title='Hl')
    time_range: str | None = Field(default=None, title='Time Range')
    """
    The time window, when the request asked for one.
    """
    safe: str | None = Field(default=None, title='Safe')
    """
    The safe-search level, when the request asked for one.
    """
    start: int | None = Field(default=0, title='Start')
    """
    The offset the page was asked for: 0 is the first page.
    """


class Country4(RootModel[str]):
    root: str = Field(..., max_length=2, min_length=2, title='Country')
    """
    The country the results are for (`gl`), two letters.
    """


class Locale4(RootModel[str]):
    root: str = Field(..., max_length=35, min_length=2, title='Locale')
    """
    The page's language (`hl`).
    """


class RequestId4(RootModel[str]):
    root: str = Field(..., max_length=128, min_length=1, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another query, another parameter, another endpoint) it is refused with 409. Use a new one for every page.
    """


class Start2(RootModel[int]):
    root: int = Field(..., ge=0, le=190, multiple_of=10, title='Start')
    """
    Offset of the first result: 0 or omitted is the first page, 10 the second. Each page is a request of its own; the answer's `pagination.next_start` is the value for the next one.
    """


class VideosSearchRequest(BaseModel):
    """
    What a caller may ask of Google Videos.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    query: str = Field(..., max_length=500, min_length=1, title='Query')
    """
    What to look for.
    """
    country: Country4 | None = Field(default=None, title='Country')
    """
    The country the results are for (`gl`), two letters.
    """
    locale: Locale4 | None = Field(default=None, title='Locale')
    """
    The page's language (`hl`).
    """
    time_range: Literal['day', 'week', 'month', 'year'] | None = Field(
        default=None, title='Time Range'
    )
    """
    Only results from the past day, week, month or year. Omitted: any time.
    """
    safe: Literal['off', 'moderate', 'strict'] | None = Field(
        default=None, title='Safe'
    )
    """
    Safe search. Omitted or `off`: unfiltered.
    """
    format: Literal['json', 'html', 'both'] | None = Field(
        default='json', title='Format'
    )
    """
    What an answered request returns. `json`: the results. `html`: Google's page itself as `text/html`, with the request's id and verdict in the `X-Search-Id` and `X-Verdict` headers. `both`: the results with the page added as `html`. The page comes only with the request that asked Google: it is not stored, so a repeated `request_id` is answered without it (`both`) or refused with 409 (`html`).
    """
    max_attempts: MaxAttempts3 | None = Field(default=None, title='Max Attempts')
    """
    How many times Google is asked at most, each through another session.
    """
    request_id: RequestId4 | None = Field(default=None, title='Request Id')
    """
    Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another query, another parameter, another endpoint) it is refused with 409. Use a new one for every page.
    """
    start: Start2 | None = Field(default=None, title='Start')
    """
    Offset of the first result: 0 or omitted is the first page, 10 the second. Each page is a request of its own; the answer's `pagination.next_start` is the value for the next one.
    """


class VideosSearchResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    search_metadata: PageMetadata
    search_parameters: VideosParameters
    video_results: list[VideoItem] = Field(..., title='Video Results')
    pagination: TabPagination
    html: str | None = Field(default=None, title='Html')
    """
    Google's page, for `format: "both"`.
    """


class AiOverviewResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    text: str = Field(..., title='Text')
    """
    The overview's text. With sources: a paragraph or heading per line, list items after `•`.
    """
    sources: list[AiSourceResponse] | None = Field(default=None, title='Sources')
    """
    The pages Google cites for it. On `/v1/search/light`.
    """
    via: str | None = Field(default=None, title='Via')
    """
    `page`: it came in the results page. `async`: Google loads it after the page, and it was asked for.
    """


class AiOverviewSearchResponse(BaseModel):
    """
    What `/v1/search/ai-overview` answers: the overview of a search, and nothing else of its page.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    search_metadata: SearchMetadata
    search_parameters: SearchParameters
    ai_overview: AiOverviewResponse | None = None
    """
    The overview, with the pages Google cites for it. Absent when Google gave none for the query: it writes one for some queries, languages and countries only.
    """
    ai_state: str | None = Field(default=None, title='Ai State')
    """
    What the results page showed of an overview: `complete`, `thinking` (Google was still writing it) or `absent`.
    """
    error: str | None = Field(default=None, title='Error')


class ClientLimitsResponse(BaseModel):
    """
    A client's limits. With limits enforced, also what it has in use at this moment.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    enforced: bool = Field(..., title='Enforced')
    """
    False while the limits are not applied: nothing is refused for them.
    """
    account: TierLimitsNow
    """
    The account's limits: every request of the client counts on them together, whichever product and endpoint it is of.
    """
    tiers: dict[str, TierLimitsNow] = Field(..., title='Tiers')
    """
    `full` and `rendered`: the caps of `/v1/search` and `/v1/search/rendered`, which a request of theirs is held to besides the account's. `light` is the account's own numbers again, for a reader from before the account's limits were one count.
    """


class ExportResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    period: dict[str, Any] = Field(..., title='Period')
    """
    The period the rows cover, as it was resolved.
    """
    searches: list[Search] = Field(..., title='Searches')
    """
    The searches of the period in the order asked for, one page.
    """
    next_cursor: str | None = Field(..., title='Next Cursor')
    """
    Pass as `cursor` for the next page; null on the last one.
    """


class HTTPValidationError(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    detail: list[ValidationError] | None = Field(default=None, title='Detail')


class ImagesSearchResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    search_metadata: PageMetadata
    search_parameters: ImagesParameters
    image_results: list[ImageItem] = Field(..., title='Image Results')
    html: str | None = Field(default=None, title='Html')
    """
    Google's page, for `format: "both"`.
    """


class LlmLimitsResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    concurrency: LlmConcurrency
    rate: LlmRate
    parallel: LlmParallel
    bulk_max_items: int = Field(..., title='Bulk Max Items')
    """
    Tasks in one bulk call.
    """
    wait_max_seconds: int = Field(..., title='Wait Max Seconds')
    """
    Longest `wait_seconds` of a create.
    """


class LlmTask(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., title='Id')
    engine: str = Field(..., title='Engine')
    country: str = Field(..., title='Country')
    prompt: str = Field(..., title='Prompt')
    tag: str | None = Field(..., title='Tag')
    status: Literal[
        'queued', 'running', 'completed', 'failed', 'expired', 'cancelled'
    ] = Field(..., title='Status')
    outcome: (
        Literal[
            'answer', 'refused', 'empty', 'blocked', 'unavailable', 'timeout', 'error'
        ]
        | None
    ) = Field(..., title='Outcome')
    created_at: AwareDatetime = Field(..., title='Created At')
    completed_at: AwareDatetime | None = Field(..., title='Completed At')
    answer: LlmAnswer | None
    sources: list[LlmSource] = Field(..., title='Sources')
    credits_charged: int = Field(..., title='Credits Charged')
    receipt: LlmReceipt | None
    error: LlmTaskError | None


class LlmTaskPage(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    tasks: list[LlmTask] = Field(..., title='Tasks')
    next_cursor: str | None = Field(..., title='Next Cursor')


class LlmUsageExport(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    period: LlmUsagePeriod
    tasks: list[LlmUsageTask] = Field(..., title='Tasks')
    next_cursor: str | None = Field(..., title='Next Cursor')


class ResolveResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    id: str = Field(..., title='Id')
    """
    The search's id.
    """
    status: Literal['complete', 'pending', 'not_requested'] = Field(..., title='Status')
    """
    `complete`: every link has its address, or none to find. `pending`: the links are queued and resolve in the background, one by one: the first in about a second, all of a page's in 40-75 s; read them with `GET /v1/resolve/{id}` after `retry_after`. `not_requested` (GET only): no `POST /v1/resolve` was made for these links.
    """
    retry_after: int | None = Field(default=None, title='Retry After')
    """
    Seconds to wait before reading again.
    """
    links: list[ResolvedLink] = Field(..., title='Links')


class SearchResponse(BaseModel):
    """
    Shaped after the block layout callers already know from comparable SERP APIs.

    Blocks Google did not put on the page are omitted rather than returned empty, so a caller can
    tell "not present" from "present and empty".
    """

    model_config = ConfigDict(
        extra='allow',
    )
    search_metadata: SearchMetadata
    search_parameters: SearchParameters
    search_information: SearchInformation
    organic_results: list[OrganicResult] = Field(..., title='Organic Results')
    organic_success: bool = Field(..., title='Organic Success')
    pagination: Pagination
    knowledge_graph: KnowledgeGraphResponse | None = None
    ai_overview: AiOverviewResponse | None = None
    related_questions: list[RelatedQuestionResponse] | None = Field(
        default=None, title='Related Questions'
    )
    related_searches: list[RelatedSearchResponse] | None = Field(
        default=None, title='Related Searches'
    )
    local_results: list[LocalResultResponse] | None = Field(
        default=None, title='Local Results'
    )
    ads: list[AdResponse] | None = Field(default=None, title='Ads')
    html: str | None = Field(default=None, title='Html')
    """
    The page the results were read from, as it was fetched. Only for `format: "both"`.
    """
    error: str | None = Field(default=None, title='Error')


class LightSearchResponse(BaseModel):
    """
    What `/v1/search/light` answers: one page, and with `pages` above 1 every page the call served.
    """

    model_config = ConfigDict(
        extra='allow',
    )
    search_metadata: SearchMetadata
    search_parameters: SearchParameters
    search_information: SearchInformation
    organic_results: list[OrganicResult] = Field(..., title='Organic Results')
    organic_success: bool = Field(..., title='Organic Success')
    pagination: Pagination
    knowledge_graph: KnowledgeGraphResponse | None = None
    ai_overview: AiOverviewResponse | None = None
    related_questions: list[RelatedQuestionResponse] | None = Field(
        default=None, title='Related Questions'
    )
    related_searches: list[RelatedSearchResponse] | None = Field(
        default=None, title='Related Searches'
    )
    local_results: list[LocalResultResponse] | None = Field(
        default=None, title='Local Results'
    )
    ads: list[AdResponse] | None = Field(default=None, title='Ads')
    html: str | None = Field(default=None, title='Html')
    """
    The page the results were read from, as it was fetched. Only for `format: "both"`.
    """
    error: str | None = Field(default=None, title='Error')
    pages: list[SearchResponse] | None = Field(default=None, title='Pages')
    """
    With `pages` above 1 and page 1 served: every page served, page 1 first, each as a page alone is answered (the fields above are page 1's too). Each was a search of its own; a page that did not come back is not in it. Absent otherwise.
    """
    pages_stopped: str | None = Field(default=None, title='Pages Stopped')
    """
    Why fewer pages than asked came back: the verdict of the page that did not (`no_results` when Google had no more), `capacity`, `monthly` (the plan's searches this month are used), `clock` (no page is started past 12 s), `conflict`, `error`, or, for a repeated `request_id`, `not_asked` (the call that searched never asked that page). Absent when all of them did.
    """


class LlmBulkResponse(BaseModel):
    model_config = ConfigDict(
        extra='allow',
    )
    tasks: list[LlmTask] = Field(..., title='Tasks')
