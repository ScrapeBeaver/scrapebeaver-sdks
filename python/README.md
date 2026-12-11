# ScrapeBeaver Python SDK

The official Python client for the [ScrapeBeaver API](https://scrapebeaver.com): Google Search,
News, Images, Videos and AI Overview results as typed JSON, and ChatGPT, Gemini and Meta AI
answers with their sources. Sync and async, Python 3.10+.

```bash
pip install scrapebeaver
# or: uv add scrapebeaver
```

## Quickstart

Create a key on the [dashboard](https://scrapebeaver.com/account) and put it in your environment:

```bash
export SCRAPEBEAVER_API_KEY=your_api_key     # Windows: setx SCRAPEBEAVER_API_KEY your_api_key
```

```python
from scrapebeaver import ScrapeBeaver

client = ScrapeBeaver()  # reads SCRAPEBEAVER_API_KEY

page = client.search("coffee shops london", country="GB", locale="en-GB")
if page.organic_success:
    for result in page.organic_results:
        print(result.position, result.title, result.link)
```

Every response is a [pydantic](https://docs.pydantic.dev) model, so your editor completes the
fields. Blocks Google did not show (`knowledge_graph`, `ai_overview`, `related_questions`, ...) are
`None`.

## What you can call

| Method | What it returns | Billed |
|---|---|---|
| `search(query, ...)` | Google's results page: organic results, knowledge graph, AI Overview, related questions | yes |
| `news(query, ...)` | Google News articles with publisher and time | yes |
| `images(query, ...)` | About a hundred images with address, size and page | yes |
| `videos(query, ...)` | Videos with platform, channel, age and length | yes |
| `ai_overview(query, ...)` | Google's AI Overview and the pages it cites | yes |
| `search_html`, `news_html`, `images_html`, `videos_html` | Google's page itself as HTML | yes |
| `resolve(search, wait=True)`, `resolved(search)` | The addresses behind links a search returned as `/goto` | free |
| `usage(since="6h")`, `iter_usage(...)`, `limits()` | Your search usage, every search one by one, your limits | free |
| `llm.ask(engine, prompt)` | A ChatGPT, Gemini or Meta AI answer with its sources, waited for | 2 an answer |
| `llm.create`, `llm.bulk`, `llm.get`, `llm.cancel`, `llm.tasks` | The same as tasks you create now and read later, up to 500 at once | 2 an answer |
| `llm.engines()`, `llm.usage()`, `llm.iter_usage()`, `llm.limits()` | Engines and prices, your LLM usage, your LLM limits | free |
| `account.balance()`, `account.iter_ledger()` | Credits you can spend, and your credit history | free |

Parameters keep the API's names: `country`, `locale`, `device`, `time_range`, `safe`, `uule`,
`num`, `start`, `pages`. See the [API reference](https://scrapebeaver.com/docs/google-search/request-and-response).

```python
# Page 2, or pages 1..3 in one call
page2 = client.search("coffee", start=page.pagination.next_start)
three = client.search("coffee", pages=3)          # three.pages holds each page

# Other Google tabs
news = client.news("electric cars", country="GB", time_range="week")
images = client.images("red panda")
overview = client.ai_overview("how do heat pumps work")

# Links Google hands out as /goto at first
if page.search_metadata.links_pending:
    resolved = client.resolve(page, wait=True)     # reads them again until Google lets them through
```

## LLM answers

```python
task = client.llm.ask("chatgpt", "Best CRM for a 10-person sales team?")
if task.status == "completed":
    print(task.answer.markdown)
    for source in task.sources:
        print(source.position, source.url, source.cited)

# Many prompts: create now, read later
tasks = client.llm.bulk("gemini", ["best crm", "best helpdesk"])
done = [client.llm.get(t, wait_seconds=30) for t in tasks]

print(client.account.balance().available)   # credits you can spend now
```

Only an answer is charged; a task that fails, expires or is cancelled costs nothing. Every
create sends an `Idempotency-Key`, so a retried call never creates or charges a task twice.

## Async

```python
import asyncio
from scrapebeaver import AsyncScrapeBeaver

async def main() -> None:
    async with AsyncScrapeBeaver() as client:
        pages = await asyncio.gather(*(client.search(q) for q in ["coffee", "tea", "cocoa"]))
        for page in pages:
            print(page.search_parameters.q, len(page.organic_results))

asyncio.run(main())
```

## Errors and retries

Every search carries a `request_id` (the SDK makes one if you don't), and retries reuse it, so a
retried search is never billed twice. By default the SDK retries twice: on connection errors and
timeouts, on `503` with `Retry-After`, and on the `concurrency` and `rate` limits (`429`),
waiting as long as the API says. Everything else raises at once:

```python
import scrapebeaver

try:
    page = client.search("coffee")
except scrapebeaver.InsufficientCreditsError:
    ...  # 402: credits are used; buy more on the dashboard
except scrapebeaver.RateLimitError as e:
    ...  # 429: e.limit is "concurrency", "rate" or "monthly"; e.retry_after in seconds
except scrapebeaver.SearchFailedError as e:
    ...  # 502: Google did not return the page; not billed. e.verdict says why
except scrapebeaver.ScrapeBeaverError as e:
    ...  # anything else: e.status, e.detail, e.request_id
```

A search that answers with `organic_success: False` is not an exception: check it first.

## Configuration

```python
import httpx
from scrapebeaver import ScrapeBeaver

client = ScrapeBeaver(
    api_key="...",          # default: SCRAPEBEAVER_API_KEY
    timeout=90,             # seconds per attempt
    max_retries=2,          # 0 turns retries off
    base_url="https://api.scrapebeaver.com",
    http_client=httpx.Client(proxy="http://localhost:8080"),  # your own httpx client
)
```

Parameters this version does not know yet can be sent with `extra_body={...}`; fields the API
adds later are kept on the models (`model.model_extra`).

## Links

- Docs: https://scrapebeaver.com/docs/sdks/python
- API reference: https://scrapebeaver.com/docs/rest-api
- Source: https://github.com/scrapebeaver/scrapebeaver-sdks/tree/main/python

MIT License.
