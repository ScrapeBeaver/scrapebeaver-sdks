# ScrapeBeaver::LlmBulkRequest

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **items** | [**Array&lt;LlmBulkItem&gt;**](LlmBulkItem.md) |  |  |
| **deadline_seconds** | **Integer** |  | [optional][default to 86400] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmBulkRequest.new(
  items: null,
  deadline_seconds: null
)
```

