# ScrapeBeaver::ProductFigures

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **product** | **String** |  |  |
| **requests** | **Integer** | Requests made to the product&#39;s endpoints. |  |
| **succeeded** | **Integer** | Requests that answered with results. |  |
| **credits** | **Integer** | Credits they cost. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ProductFigures.new(
  product: null,
  requests: null,
  succeeded: null,
  credits: null
)
```

