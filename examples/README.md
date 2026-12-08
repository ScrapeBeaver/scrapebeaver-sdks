# Example apps

Three small real programs, one per SDK, each installed the way a user installs it.

| App | SDK | What it does | Credits per run |
|---|---|---|---|
| [`python-rank-tracker`](python-rank-tracker) | Python (async) | Where a site ranks on Google for each keyword | 1 per keyword and page |
| [`typescript-news-digest`](typescript-news-digest) | TypeScript | A Markdown digest of the last day's Google News per topic | 1 per topic |
| [`go-serp-monitor`](go-serp-monitor) | Go | Top results and AI Overview for several queries at once | 1 per query |

```bash
export SCRAPEBEAVER_API_KEY=your_api_key

# from the registries
pip install scrapebeaver && python python-rank-tracker/rank.py scrapebeaver.com "serp api"
cd typescript-news-digest && npm install && node digest.ts "electric cars"
cd go-serp-monitor && go run . "best crm"

# or against this repository's unreleased code: builds each SDK and installs the build
./run-local.sh
```
