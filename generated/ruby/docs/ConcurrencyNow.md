# ScrapeBeaver::ConcurrencyNow

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **limit** | **Integer** | Searches the client may have in flight on this tier. |  |
| **in_flight** | **Integer** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ConcurrencyNow.new(
  limit: null,
  in_flight: null
)
```

