# ScrapeBeaver::LlmParallel

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **limit** | **Integer** | Tasks of the account that run at once; the others wait in the queue. |  |
| **running** | **Integer** | Tasks running now. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmParallel.new(
  limit: null,
  running: null
)
```

