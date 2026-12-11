# ScrapeBeaver::LlmTiming

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **answer_seconds** | [**LlmSpread**](LlmSpread.md) | Creation to answer, over the completed tasks. |  |
| **queue_seconds** | [**LlmSpread**](LlmSpread.md) | Creation to a worker&#39;s first claim, over the tasks claimed. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmTiming.new(
  answer_seconds: null,
  queue_seconds: null
)
```

