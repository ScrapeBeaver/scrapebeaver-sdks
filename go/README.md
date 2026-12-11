# ScrapeBeaver Go SDK

The official Go client for the [ScrapeBeaver API](https://scrapebeaver.com): Google Search, News,
Images, Videos and AI Overview results as typed structs, and ChatGPT, Gemini and Meta AI answers
with their sources. Standard library only, Go 1.23+.

```bash
go get github.com/scrapebeaver/scrapebeaver-sdks/go
```

## Quickstart

Create a key on the [dashboard](https://scrapebeaver.com/account) and put it in your environment:

```bash
export SCRAPEBEAVER_API_KEY=your_api_key     # Windows: setx SCRAPEBEAVER_API_KEY your_api_key
```

```go
package main

import (
	"context"
	"fmt"
	"log"

	scrapebeaver "github.com/scrapebeaver/scrapebeaver-sdks/go"
)

func main() {
	client, err := scrapebeaver.NewClient() // reads SCRAPEBEAVER_API_KEY
	if err != nil {
		log.Fatal(err)
	}
	page, err := client.Search(context.Background(), scrapebeaver.SearchParams{
		Query: "coffee shops london", Country: "GB", Locale: "en-GB",
	})
	if err != nil {
		log.Fatal(err)
	}
	for _, r := range page.OrganicResults {
		fmt.Println(r.Position, r.Title, r.Link)
	}
}
```

Fields carry the API's names as JSON tags (`OrganicResults` is `organic_results`). Blocks Google
did not show (`KnowledgeGraph`, `AIOverview`, ...) are nil.

## What you can call

| Method | What it returns | Billed |
|---|---|---|
| `Search(ctx, SearchParams)` | Google's results page: organic results, knowledge graph, AI Overview, related questions | yes |
| `News(ctx, NewsParams)` | Google News articles with publisher and time | yes |
| `Images(ctx, ImagesParams)` | About a hundred images with address, size and page | yes |
| `Videos(ctx, VideosParams)` | Videos with platform, channel, age and length | yes |
| `AIOverview(ctx, AIOverviewParams)` | Google's AI Overview and the pages it cites | yes |
| `SearchHTML`, `NewsHTML`, `ImagesHTML`, `VideosHTML` | Google's page itself as HTML | yes |
| `Resolve(ctx, ResolveParams{ID, Wait: true})`, `Resolved(ctx, id)` | The addresses behind links a search returned as `/goto` | free |
| `Usage`, `IterUsage`, `Limits` | Your search usage, every search one by one, your limits | free |
| `LLM.Ask(ctx, engine, prompt, LLMAskParams{})` | A ChatGPT, Gemini or Meta AI answer with its sources, waited for | 2 an answer |
| `LLM.Create`, `LLM.Bulk`, `LLM.Get`, `LLM.Cancel`, `LLM.Tasks` | The same as tasks you create now and read later, up to 500 at once | 2 an answer |
| `LLM.Engines`, `LLM.Usage`, `LLM.IterUsage`, `LLM.Limits` | Engines and prices, your LLM usage, your LLM limits | free |
| `Account.Balance`, `Account.IterLedger` | Credits you can spend, and your credit history | free |

```go
// Page 2, or pages 1..3 in one call
page2, err := client.Search(ctx, scrapebeaver.SearchParams{Query: "coffee", Start: page.Pagination.NextStart})
three, err := client.Search(ctx, scrapebeaver.SearchParams{Query: "coffee", Pages: 3}) // three.Pages

// Other Google tabs
news, err := client.News(ctx, scrapebeaver.NewsParams{Query: "electric cars", Country: "GB", TimeRange: "week"})

// Every search of the last 6 hours (usage reaches back 24 hours)
for row, err := range client.IterUsage(ctx, scrapebeaver.UsageParams{Since: "6h"}) { ... }
```

## LLM answers

```go
task, err := client.LLM.Ask(ctx, "chatgpt", "Best CRM for a 10-person sales team?", scrapebeaver.LLMAskParams{})
if err == nil && task.Status == "completed" {
	fmt.Println(task.Answer.Markdown)
	for _, s := range task.Sources {
		fmt.Println(s.Position, s.URL, s.Cited)
	}
}

// Many prompts: create now, read later
tasks, err := client.LLM.Bulk(ctx, "gemini", []scrapebeaver.LlmBulkItem{{Prompt: "best crm"}, {Prompt: "best helpdesk"}}, 0)
first, err := client.LLM.Get(ctx, tasks[0].ID, 30)

balance, err := client.Account.Balance(ctx) // balance.Available: credits you can spend now
```

Only an answer is charged; a task that fails, expires or is cancelled costs nothing. Every
create sends an `Idempotency-Key`, so a retried call never creates or charges a task twice.

## Errors and retries

Every search carries a `request_id` (the SDK makes one if you don't), and retries reuse it, so a
retried search is never billed twice. By default the SDK retries twice: on network errors and
timeouts, on `503` with `Retry-After`, and on the `concurrency` and `rate` limits (`429`),
waiting as long as the API says. Everything else is returned at once, as an `*APIError` that
matches one of the `Err*` kinds:

```go
page, err := client.Search(ctx, scrapebeaver.SearchParams{Query: "coffee"})
var apiErr *scrapebeaver.APIError
switch {
case errors.Is(err, scrapebeaver.ErrInsufficientCredits): // 402: buy credits on the dashboard
case errors.Is(err, scrapebeaver.ErrRateLimited):         // 429: apiErr.Limit, apiErr.RetryAfter
case errors.Is(err, scrapebeaver.ErrSearchFailed):        // 502: not billed; page.SearchMetadata.Verdict
case errors.As(err, &apiErr):                             // apiErr.StatusCode, apiErr.Detail
case err != nil:                                          // network: errors.Is(err, scrapebeaver.ErrConnection)
}
```

A search that answers with `OrganicSuccess == false` is not an error: check it first.

## Configuration

```go
client, err := scrapebeaver.NewClient(
	scrapebeaver.WithAPIKey("..."),                 // default: SCRAPEBEAVER_API_KEY
	scrapebeaver.WithTimeout(90*time.Second),       // per attempt
	scrapebeaver.WithMaxRetries(2),                 // 0 turns retries off
	scrapebeaver.WithHTTPClient(&http.Client{...}), // a proxy, a custom transport
)

// Per call: a parameter this version does not know yet, a different timeout
page, err := client.Search(ctx, params,
	scrapebeaver.WithExtraBody(map[string]any{"google_domain": "google.co.uk"}),
	scrapebeaver.WithCallTimeout(30*time.Second))
```

Cancel a call with its `context`.

## Links

- Docs: https://scrapebeaver.com/docs/sdks/go
- API reference: https://scrapebeaver.com/docs/rest-api
- Source: https://github.com/scrapebeaver/scrapebeaver-sdks/tree/main/go

MIT License.
