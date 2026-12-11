# ScrapeBeaver::LimitRefused

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **detail** | **String** |  |  |
| **limit** | **String** | &#x60;concurrency&#x60;: too many searches in flight. &#x60;rate&#x60;: too many started per minute. &#x60;monthly&#x60;: the plan&#39;s searches this month are used; &#x60;retry_after&#x60; runs to the next month. Known values: &#x60;concurrency&#x60;, &#x60;rate&#x60;, &#x60;monthly&#x60;; new ones may be added. |  |
| **allowed** | **Integer** | The limit&#39;s value: searches in flight, searches started per minute, or searches a month. |  |
| **retry_after** | **Integer** | Seconds to wait; the same number as the &#x60;Retry-After&#x60; header. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LimitRefused.new(
  detail: null,
  limit: null,
  allowed: null,
  retry_after: null
)
```

