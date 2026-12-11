# ScrapeBeaver::LlmLimitsResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **concurrency** | [**LlmConcurrency**](LlmConcurrency.md) |  |  |
| **rate** | [**LlmRate**](LlmRate.md) |  |  |
| **parallel** | [**LlmParallel**](LlmParallel.md) |  |  |
| **bulk_max_items** | **Integer** | Tasks in one bulk call. |  |
| **wait_max_seconds** | **Integer** | Longest &#x60;wait_seconds&#x60; of a create. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmLimitsResponse.new(
  concurrency: null,
  rate: null,
  parallel: null,
  bulk_max_items: null,
  wait_max_seconds: null
)
```

