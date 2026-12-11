# ScrapeBeaver for Ruby

Ruby client for the [ScrapeBeaver API](https://scrapebeaver.com/docs): Google Search, News, Images, Videos and
AI Overview results as JSON, answers of ChatGPT, Gemini and Meta AI with their sources, and your credits.
Generated from the API's OpenAPI spec.

```bash
gem install scrapebeaver
```

```ruby
require "scrapebeaver"

ScrapeBeaver.configure do |config|
  config.api_key["X-API-Key"] = ENV.fetch("SCRAPEBEAVER_API_KEY")
end

# Google Search (1 credit)
page = ScrapeBeaver::SearchApi.new.search(ScrapeBeaver::LightSearchRequest.new(query: "best crm software", country: "US"))
page.organic_results.each { |r| puts "#{r.position}. #{r.title} #{r.link}" }

# An LLM answer (2 credits, only for an answer): wait up to 30 s, then read the task again
llm = ScrapeBeaver::LLMApi.new
task = llm.create_llm_task("chatgpt", ScrapeBeaver::LlmTaskRequest.new(prompt: "Best CRM for a small team?", wait_seconds: 30))
task = llm.get_llm_task(task.id, wait_seconds: 30) while %w[queued running].include?(task.status)
puts task.answer&.markdown

# Credits
puts ScrapeBeaver::AccountApi.new.get_balance.available
```

An error answer raises `ScrapeBeaver::ApiError` with `code` (the HTTP status) and `response_body`.

| Class | Methods |
|---|---|
| `SearchApi` | `search`, `search_news`, `search_images`, `search_videos`, `search_ai_overview`, `resolve_links`, `get_resolved_links`, `get_search_usage`, `export_search_usage`, `get_search_limits` |
| `LLMApi` | `create_llm_task`, `create_llm_tasks`, `get_llm_task`, `cancel_llm_task`, `list_llm_tasks`, `list_llm_engines`, `get_llm_usage`, `export_llm_usage`, `get_llm_limits` |
| `AccountApi` | `get_balance`, `get_ledger` |

Every method and model: [docs/](docs). API reference: https://scrapebeaver.com/docs. License: MIT.
