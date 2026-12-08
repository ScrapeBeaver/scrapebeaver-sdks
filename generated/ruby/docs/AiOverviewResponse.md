# ScrapeBeaver::AiOverviewResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **text** | **String** | The overview&#39;s text. With sources: a paragraph or heading per line, list items after &#x60;•&#x60;. |  |
| **sources** | [**Array&lt;AiSourceResponse&gt;**](AiSourceResponse.md) |  | [optional] |
| **via** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::AiOverviewResponse.new(
  text: null,
  sources: null,
  via: null
)
```

