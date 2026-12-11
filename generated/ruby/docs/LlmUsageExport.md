# ScrapeBeaver::LlmUsageExport

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **period** | [**LlmUsagePeriod**](LlmUsagePeriod.md) |  |  |
| **tasks** | [**Array&lt;LlmUsageTask&gt;**](LlmUsageTask.md) |  |  |
| **next_cursor** | **String** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmUsageExport.new(
  period: null,
  tasks: null,
  next_cursor: null
)
```

