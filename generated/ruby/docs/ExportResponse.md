# ScrapeBeaver::ExportResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **period** | **Object** | The period the rows cover, as it was resolved. |  |
| **searches** | [**Array&lt;Search&gt;**](Search.md) | The searches of the period in the order asked for, one page. |  |
| **next_cursor** | **String** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ExportResponse.new(
  period: null,
  searches: null,
  next_cursor: null
)
```

