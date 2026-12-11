# One design for every SDK

Every ScrapeBeaver SDK follows this document, so a developer who knows one knows them all and the
docs can show the same example in every language. Python, TypeScript and Go are written by hand;
the other languages are generated from `openapi/openapi.json` and follow it as far as a generator
allows (method names come from the `operationId`s set in `scripts/public_openapi.py`).

## What an SDK covers

Only what an API key can call (`openapi/openapi.json`):

| Method (Python / TS / Go) | Endpoint | Billed |
|---|---|---|
| `search` / `search` / `Search` | `POST /v1/search/light` | yes |
| `news` / `news` / `News` | `POST /v1/search/news` | yes |
| `images` / `images` / `Images` | `POST /v1/search/images` | yes |
| `videos` / `videos` / `Videos` | `POST /v1/search/videos` | yes |
| `ai_overview` / `aiOverview` / `AIOverview` | `POST /v1/search/ai-overview` | yes |
| `resolve` / `resolve` / `Resolve` | `POST /v1/resolve` | no |
| `resolved` / `resolved` / `Resolved` | `GET /v1/resolve/{id}` | no |
| `usage` / `usage` / `Usage` | `GET /v1/search/usage` | no |
| `usage_export` / `usageExport` / `UsageExport` | `GET /v1/search/usage/export` | no |
| `limits` / `limits` / `Limits` | `GET /v1/search/limits` | no |
| `llm.ask` / `llm.ask` / `LLM.Ask` | `POST /v1/llm/{engine}/tasks`, then `GET /v1/llm/tasks/{id}` until done | yes, an answer only |
| `llm.create` / `llm.create` / `LLM.Create` | `POST /v1/llm/{engine}/tasks` | yes, an answer only |
| `llm.bulk` / `llm.bulk` / `LLM.Bulk` | `POST /v1/llm/{engine}/tasks/bulk` | yes, an answer only |
| `llm.get` / `llm.cancel` / `llm.tasks` | `GET /v1/llm/tasks/{id}`, `POST .../cancel`, `GET /v1/llm/tasks` | no |
| `llm.engines` / `llm.usage` / `llm.usage_export` / `llm.limits` | `GET /v1/llm/engines`, `/usage`, `/usage/export`, `/limits` | no |
| `account.balance` / `account.ledger` | `GET /v1/account/balance`, `GET /v1/account/ledger` | no |

The LLM engine is an open string (`chatgpt`, `gemini`, `meta_ai` today), so a new engine needs no
new SDK. The LLM API's reserved `webhook_url` is not offered.

Plus two helpers: the HTML of a page (`format: "html"`) as its own method (`search_html`,
`searchHtml`, `SearchHTML`, and the same for news, images, videos) returning the page and its
`X-Search-Id` / `X-Verdict` headers; and an iterator over every row of `usage/export` that follows
`next_cursor` (and the same for LLM tasks, LLM usage and the account ledger).

Dashboard routes (sign-in, keys, billing) are not part of any SDK.

## The client

- Key: argument first, else `SCRAPEBEAVER_API_KEY`, else `SCRAPEBEAVER_KEY` (the name the site's
  docs use). No key: the constructor fails at once with a clear message, not the first request.
- Base URL: `https://api.scrapebeaver.com`, overridable by argument or `SCRAPEBEAVER_BASE_URL`.
- Sent as `X-API-Key`, with `User-Agent: scrapebeaver-<lang>/<version>`.
- Timeout 90 s per attempt (the API's own budget); `resolve(wait=true)` uses 200 s; an LLM call that
  waits on the server uses its `wait_seconds` + 30 s, and `llm.ask` 300 s in all.
- Parameters and response fields keep the API's own names (`time_range`, `organic_results`) in
  Python and TypeScript, as Stripe's and OpenAI's SDKs do, so one API reference serves every
  language; Go uses exported Go names (`TimeRange`) with the API's names as JSON tags. Unknown
  future parameters can be passed through (`extra_body` / `extraBody` / `Extra`), so an SDK never
  blocks a field the API already has.
- Responses are typed models that keep unknown fields: a new field in the API never breaks an
  old SDK.

## Idempotency and retries

Each search gets a `request_id` (UUID v4) unless the caller gives one, and every retry of that
call reuses it. The API answers a repeated id from what it stored, so a retry never pays twice.
An LLM task gets an `Idempotency-Key` header the same way (one per item of a bulk call): a retry
gets the same task back and is not charged again.

`max_retries` defaults to 2. What is retried, and how long the SDK waits:

| Outcome | Retried | Wait |
|---|---|---|
| Connection error, timeout | yes | backoff 0.5 s × 2^n, jittered, max 8 s |
| `503` with `Retry-After` | yes | `Retry-After` (capped at 30 s) |
| `429` `concurrency` or `rate` | yes | `retry_after` (capped at 60 s) |
| `409` on a retry (the first attempt is still running), `409` `idempotency_in_progress` | yes | backoff |
| `429` `monthly`, `402`, `401`, `403`, `404`, `409` on a first attempt, `422` | no | — |
| `502` (Google did not give the page; not billed) | no | — |
| `503` without `Retry-After` | no | — |

## Errors

One base error per SDK (`ScrapeBeaverError`) with `status`, `detail`, `code`, the parsed `body` and
the `request_id`. The search API answers errors as `{"detail": ...}`, the LLM and account APIs as
`{"error": {"code", "message", "retryable", "request_id", "details"}}`; every SDK reads both, and
`code` is the latter's (`rate_limited`, `insufficient_credits`, ...). Sub-types by meaning, not by
number:

| Error | Status | Extra fields |
|---|---|---|
| `AuthenticationError` | 401, 403 | |
| `InsufficientCreditsError` | 402 | `balance` |
| `RateLimitError` | 429 | `limit` (`concurrency`, `rate`, `monthly`), `allowed`, `retry_after` |
| `ConflictError` | 409 | |
| `InvalidRequestError` | 400, 404, 422 | `errors` (FastAPI's list) |
| `SearchFailedError` | 502 | `response`: the typed body with `search_metadata.verdict` |
| `ServiceUnavailableError` | 503 | `retry_after` |
| `APIConnectionError` / `TimeoutError` | — | the cause |

A light search that answers `200` with `organic_success: false` is not an error: it is returned,
and the docs tell the reader to check `organic_success` first, as the API docs do.

## Versions and releases

Each SDK has its own semver and its own tag: `python-v0.1.0`, `typescript-v0.1.0`, `go/v0.1.0`
(Go needs the folder as the tag prefix). Generated clients have one tag each: `ruby-v0.2.0`, `csharp-v0.2.0`, `java-v0.2.0`, and `v0.2.0` for PHP (Packagist reads no prefix),
and follow the spec. A release publishes from CI only.

## Tests

Each SDK has unit tests against a mock server (no network, no key) covering the request bodies,
the errors and every row of the retry table above, and a live test that runs only when
`SCRAPEBEAVER_API_KEY` is set and spends at most a few credits. Each also has a small example app
in `examples/` that installs the SDK from its package, as a user would.
