# ScrapeBeaver SDKs

Client libraries for the [ScrapeBeaver API](https://scrapebeaver.com): Google Search, News,
Images, Videos and AI Overview results as JSON, and answers from ChatGPT, Gemini and Meta AI
with the sources they cite. One API key (`psk_…`) works for every product.

| Language | Folder | Install | Kind |
|---|---|---|---|
| Python 3.10+ | [`python/`](python) | `pip install scrapebeaver` | hand-written, sync + async |
| TypeScript / JavaScript | [`typescript/`](typescript) | `npm install scrapebeaver` | hand-written, no dependencies |
| Go 1.23+ | [`go/`](go) | `go get github.com/scrapebeaver/scrapebeaver-sdks/go` | hand-written, standard library only |
| Java 11+ | [`generated/java/`](generated/java) | not published yet | generated |
| C# / .NET 8 | [`generated/csharp/`](generated/csharp) | not published yet | generated |
| PHP | [`generated/php/`](generated/php) | not published yet | generated |
| Ruby | [`generated/ruby/`](generated/ruby) | not published yet | generated |

The hand-written SDKs share one design ([docs/DESIGN.md](docs/DESIGN.md)): the same methods,
`SCRAPEBEAVER_API_KEY` from the environment, a `request_id` on every search so retries are never
billed twice, the same retry rules and the same error kinds.

## What the SDKs call

Every endpoint is on `https://api.scrapebeaver.com` and takes the key as `X-API-Key` (or
`Authorization: Bearer`). Method names: Python, TypeScript, Go.

### Google Search

| Endpoint | What it does | Credits | Method |
|---|---|---|---|
| `POST /v1/search/light` | Google's results page: organic results, knowledge graph, AI Overview, related questions | 1 a page | `search` · `search` · `Search` |
| `POST /v1/search/news` | Google News articles | 1 | `news` · `news` · `News` |
| `POST /v1/search/images` | About a hundred Google Images results | 2 | `images` · `images` · `Images` |
| `POST /v1/search/videos` | Google Videos results | 1 | `videos` · `videos` · `Videos` |
| `POST /v1/search/ai-overview` | Google's AI Overview and the pages it cites | 1 | `ai_overview` · `aiOverview` · `AIOverview` |
| `POST /v1/resolve` | Queues a search's `/goto` links to be turned into site addresses; answers at once, `pending` while the addresses come in (all of a page's in 40-75 s) | free | `resolve` · `resolve` · `Resolve` |
| `GET /v1/resolve/{search_id}` | What those links resolved to so far | free | `resolved` · `resolved` · `Resolved` |
| `GET /v1/search/usage` | Searches and credits over a period, within the last 24 hours | free | `usage` · `usage` · `Usage` |
| `GET /v1/search/usage/export` | The searches of a period, one row each, paged | free | `usage_export`, `iter_usage` · `usageExport`, `iterUsage` · `UsageExport`, `IterUsage` |
| `GET /v1/search/limits` | Concurrency and per-minute limits, and what is in use | free | `limits` · `limits` · `Limits` |

With `wait`, `resolve` reads `GET /v1/resolve/{search_id}` again after each `retry_after` until
the links are `complete` (200 s at most).

### LLM answers: `client.llm`

A task is one prompt asked of one engine (`chatgpt`, `gemini`, `meta_ai`; the list comes from
the API, so a new engine needs no new SDK). Only an answer is charged; a task that fails,
expires or is cancelled costs nothing.

| Endpoint | What it does | Credits | Method |
|---|---|---|---|
| `POST /v1/llm/{engine}/tasks` | Creates a task; with `wait_seconds` (up to 90) the call waits for the answer | 2 an answer | `create` · `create` · `Create` |
| `POST /v1/llm/{engine}/tasks/bulk` | Creates up to 500 tasks at once, all or none | 2 an answer | `bulk` · `bulk` · `Bulk` |
| `GET /v1/llm/tasks/{task_id}` | One task, finished or not; `wait_seconds` (up to 30) waits for it | free | `get` · `get` · `Get` |
| `POST /v1/llm/tasks/{task_id}/cancel` | Cancels a task that has not finished | free | `cancel` · `cancel` · `Cancel` |
| `GET /v1/llm/tasks` | Your tasks, newest first, by engine, status, tag, time; paged | free | `tasks`, `iter_tasks` · `tasks`, `iterTasks` · `Tasks`, `IterTasks` |
| `GET /v1/llm/engines` | Engines available now, with price and typical time | free | `engines` · `engines` · `Engines` |
| `GET /v1/llm/usage` | Tasks, answers, failures and credits over a period (up to 31 days) | free | `usage` · `usage` · `Usage` |
| `GET /v1/llm/usage/export` | The tasks of a period, one row each, paged | free | `usage_export`, `iter_usage` · `usageExport`, `iterUsage` · `UsageExport`, `IterUsage` |
| `GET /v1/llm/limits` | Tasks at once, per minute and in parallel, and what is in use | free | `limits` · `limits` · `Limits` |

`ask(engine, prompt)` is the one-call way: it creates the task with a 90 s wait, then reads it
with 30 s waits until it has finished (5 minutes at most). Every create sends an
`Idempotency-Key` (a new one unless you pass yours), so a retried call never creates or charges
a task twice. Errors of this API come as `{"error": {"code", "message", ...}}`; the SDKs read
both this and the search API's `{"detail": ...}`, and put the code on the error.

### Account: `client.account`

| Endpoint | What it does | Credits | Method |
|---|---|---|---|
| `GET /v1/account/balance` | Credits available now, reserved for running work, and the month's allowance | free | `balance` · `balance` · `Balance` |
| `GET /v1/account/ledger` | Credit history, newest first: plans bought, credits spent per product; paged | free | `ledger`, `iter_ledger` · `ledger`, `iterLedger` · `Ledger`, `IterLedger` |

Not in the SDKs: keys and billing (they need a dashboard session), `POST /v1/search` and
`/v1/search/rendered`, and the bulk `webhook_url`, which the API has reserved but not opened.

## How the repository works

```
openapi/openapi.json      the API's OpenAPI document (search, LLM and account in one), the source of every type
scripts/generate.sh       regenerate the Python models, TypeScript types, Go structs and generated/
scripts/spec_diff.py      what changed in the API between two versions of the document
scripts/generated_spec.py the spec the generated clients are built from (generated/openapi.json): no closed
                          lists in answers, X-API-Key only, 401 listed; it says why
scripts/finish_generated.py  our README, LICENSE and package metadata on a generated client, no leftovers
generated/config/*.yaml   OpenAPI Generator settings for the generated clients, and *.README.md for each
docs/DESIGN.md            what every hand-written SDK does the same way
```

Files marked as generated are never edited by hand: change the spec and run
`scripts/generate.sh`. Each SDK's tests: `uv run pytest` in `python/`, `npm test` in
`typescript/`, `go test ./...` in `go/`.

Releases are tags (`python-vX.Y.Z`, `typescript-vX.Y.Z`, `go/vX.Y.Z`, `ruby-vX.Y.Z`,
`csharp-vX.Y.Z`, `java-vX.Y.Z`, and `vX.Y.Z` for PHP): the Release workflow publishes each to
PyPI, npm, the Go module proxy, RubyGems, NuGet or Maven Central. PHP is installed from this
repository's root `composer.json` through Packagist, which reads the `vX.Y.Z` tags itself. Questions and bugs: open
an issue, or write to dev@scrapebeaver.com.
