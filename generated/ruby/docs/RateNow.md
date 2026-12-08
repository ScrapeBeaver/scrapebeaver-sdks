# ScrapeBeaver::RateNow

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **per_minute** | **Integer** | Searches the client may start per minute on this tier. |  |
| **burst** | **Integer** | Searches that may start back to back before that pace applies. |  |
| **remaining** | **Integer** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::RateNow.new(
  per_minute: null,
  burst: null,
  remaining: null
)
```

