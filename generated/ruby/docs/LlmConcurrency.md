# ScrapeBeaver::LlmConcurrency

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **limit** | **Integer** | Unfinished (queued or running) tasks the account may have. |  |
| **in_flight** | **Integer** | Unfinished tasks it has now. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmConcurrency.new(
  limit: null,
  in_flight: null
)
```

