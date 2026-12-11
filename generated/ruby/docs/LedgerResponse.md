# ScrapeBeaver::LedgerResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **lines** | [**Array&lt;LedgerLineResponse&gt;**](LedgerLineResponse.md) |  |  |
| **next_cursor** | **String** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LedgerResponse.new(
  lines: null,
  next_cursor: null
)
```

