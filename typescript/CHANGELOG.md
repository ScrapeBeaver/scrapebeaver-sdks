# Changelog

## 0.2.0 (2026-12-11)

- LLM answers: `client.llm` asks ChatGPT, Gemini or Meta AI and returns the answer with its sources (`ask` waits for it; `create`, `bulk`, `get`, `cancel`, task list, engines, usage and limits). Only an answer is charged; every task carries an `Idempotency-Key`, so a retry is never charged twice.
- Account: `client.account` balance and credit ledger.
- Search usage and limits moved to `/v1/search/usage`, `/v1/search/usage/export` and `/v1/search/limits`.
- `resolve` queues the links and answers at once; `resolved` reads them again, and `wait` polls until they are all there (40-75 s for a page).
- `search_metadata.cached` is gone, as in the API.
- Errors read the LLM and account APIs' `{"error": {...}}` body too, and carry its `code`.

## 0.1.1 (2026-12-08)

No changes to the library. Published from GitHub Actions by npm trusted publishing (no token), with provenance.

## 0.1.0 (2026-12-08)

First release: Google Search, News, Images, Videos, AI Overview, link resolution, usage and limits; typed answers, retries that never bill twice, typed errors.
