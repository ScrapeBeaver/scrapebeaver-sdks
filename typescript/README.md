# ScrapeBeaver TypeScript / JavaScript SDK

The official client for the [ScrapeBeaver API](https://scrapebeaver.com): Google Search, News,
Images, Videos and AI Overview results as typed JSON, and ChatGPT, Gemini and Meta AI answers with
their sources. No dependencies; runs on Node 20+, Bun,
Deno, Cloudflare Workers and other edge runtimes. ESM and CommonJS.

```bash
npm install scrapebeaver
# pnpm add scrapebeaver · yarn add scrapebeaver · bun add scrapebeaver
```

## Quickstart

Create a key on the [dashboard](https://scrapebeaver.com/account) and put it in your environment:

```bash
export SCRAPEBEAVER_API_KEY=your_api_key     # Windows: setx SCRAPEBEAVER_API_KEY your_api_key
```

```ts
import { ScrapeBeaver } from 'scrapebeaver';

const client = new ScrapeBeaver(); // reads SCRAPEBEAVER_API_KEY

const page = await client.search('coffee shops london', { country: 'GB', locale: 'en-GB' });
if (page.organic_success) {
  for (const result of page.organic_results) {
    console.log(result.position, result.title, result.link);
  }
}
```

Fields and parameters keep the API's own names (`organic_results`, `time_range`), so the
[API reference](https://scrapebeaver.com/docs/google-search/request-and-response) reads the same.
Blocks Google did not show (`knowledge_graph`, `ai_overview`, ...) are absent.

## What you can call

| Method | What it returns | Billed |
|---|---|---|
| `search(query, params?)` | Google's results page: organic results, knowledge graph, AI Overview, related questions | yes |
| `news(query, params?)` | Google News articles with publisher and time | yes |
| `images(query, params?)` | About a hundred images with address, size and page | yes |
| `videos(query, params?)` | Videos with platform, channel, age and length | yes |
| `aiOverview(query, params?)` | Google's AI Overview and the pages it cites | yes |
| `searchHtml`, `newsHtml`, `imagesHtml`, `videosHtml` | Google's page itself as HTML | yes |
| `resolve(search, { wait: true })`, `resolved(search)` | The addresses behind links a search returned as `/goto` | free |
| `usage()`, `iterUsage()`, `limits()` | Your search usage, every search one by one, your limits | free |
| `llm.ask(engine, prompt)` | A ChatGPT, Gemini or Meta AI answer with its sources, waited for | 2 an answer |
| `llm.create`, `llm.bulk`, `llm.get`, `llm.cancel`, `llm.tasks` | The same as tasks you create now and read later, up to 500 at once | 2 an answer |
| `llm.engines()`, `llm.usage()`, `llm.iterUsage()`, `llm.limits()` | Engines and prices, your LLM usage, your LLM limits | free |
| `account.balance()`, `account.iterLedger()` | Credits you can spend, and your credit history | free |

```ts
// Page 2, or pages 1..3 in one call
const page2 = await client.search('coffee', { start: page.pagination.next_start ?? 10 });
const three = await client.search('coffee', { pages: 3 }); // three.pages holds each page

// Other Google tabs
const news = await client.news('electric cars', { country: 'GB', time_range: 'week' });
const images = await client.images('red panda');
const overview = await client.aiOverview('how do heat pumps work');

// Many at once
const pages = await Promise.all(['coffee', 'tea', 'cocoa'].map((q) => client.search(q)));

// Links Google hands out as /goto at first
if (page.search_metadata.links_pending) {
  const resolved = await client.resolve(page, { wait: true });
}
```

## LLM answers

```ts
const task = await client.llm.ask('chatgpt', 'Best CRM for a 10-person sales team?');
if (task.status === 'completed') {
  console.log(task.answer?.markdown);
  for (const s of task.sources) console.log(s.position, s.url, s.cited);
}

// Many prompts: create now, read later
const tasks = await client.llm.bulk('gemini', ['best crm', 'best helpdesk']);
const done = await Promise.all(tasks.map((t) => client.llm.get(t, { waitSeconds: 30 })));

console.log((await client.account.balance()).available); // credits you can spend now
```

Only an answer is charged; a task that fails, expires or is cancelled costs nothing. Every
create sends an `Idempotency-Key`, so a retried call never creates or charges a task twice.

## Errors and retries

Every search carries a `request_id` (the SDK makes one if you don't), and retries reuse it, so a
retried search is never billed twice. By default the SDK retries twice: on network errors and
timeouts, on `503` with `Retry-After`, and on the `concurrency` and `rate` limits (`429`),
waiting as long as the API says. Everything else throws at once:

```ts
import { InsufficientCreditsError, RateLimitError, ScrapeBeaverError, SearchFailedError } from 'scrapebeaver';

try {
  await client.search('coffee');
} catch (error) {
  if (error instanceof InsufficientCreditsError) { /* 402: buy credits on the dashboard */ }
  else if (error instanceof RateLimitError) { /* 429: error.limit, error.retryAfter */ }
  else if (error instanceof SearchFailedError) { /* 502: not billed; error.verdict says why */ }
  else if (error instanceof ScrapeBeaverError) { /* error.status, error.detail, error.requestId */ }
}
```

A search that answers with `organic_success: false` does not throw: check it first.

## Configuration

```ts
const client = new ScrapeBeaver({
  apiKey: '...',        // default: SCRAPEBEAVER_API_KEY
  timeout: 90_000,      // ms per attempt
  maxRetries: 2,        // 0 turns retries off
  baseURL: 'https://api.scrapebeaver.com',
  fetch: myFetch,       // your own fetch, e.g. through a proxy
});

// Per call: cancel, change the timeout, send a parameter this version does not know yet
await client.search('coffee', { signal: controller.signal, timeout: 30_000, extraBody: { google_domain: 'google.co.uk' } });
```

Keep the key on the server: in a browser it would be visible to every visitor.

## Links

- Docs: https://scrapebeaver.com/docs/sdks/typescript
- API reference: https://scrapebeaver.com/docs/rest-api
- Source: https://github.com/scrapebeaver/scrapebeaver-sdks/tree/main/typescript

MIT License.
