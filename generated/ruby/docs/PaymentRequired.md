# ScrapeBeaver::PaymentRequired

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **detail** | **String** |  |  |
| **limit** | **String** | &#x60;credits&#x60;: the paid plan&#39;s credits are used. Known values: &#x60;credits&#x60;; new ones may be added. |  |
| **balance** | **Integer** | Credits left: 0, or a few below it when searches that started together all ran. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::PaymentRequired.new(
  detail: null,
  limit: null,
  balance: null
)
```

