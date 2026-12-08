# ScrapeBeaver::ServiceUnavailable

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **detail** | **String** |  |  |
| **retry_after** | **Integer** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ServiceUnavailable.new(
  detail: null,
  retry_after: null
)
```

