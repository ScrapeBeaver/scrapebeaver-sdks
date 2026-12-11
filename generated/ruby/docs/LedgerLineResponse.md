# ScrapeBeaver::LedgerLineResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  |  |
| **kind** | **String** | Known values: &#x60;plan_period&#x60;, &#x60;refund&#x60;, &#x60;manual&#x60;, &#x60;opening&#x60;, &#x60;capture&#x60;, &#x60;capture_reversed&#x60;; new ones may be added. |  |
| **delta** | **Integer** | Change of paid credits. |  |
| **credits_used** | **Integer** |  |  |
| **plan** | **String** |  |  |
| **amount** | **String** |  |  |
| **currency** | **String** |  |  |
| **product** | **String** |  |  |
| **sku** | **String** |  |  |
| **ref** | **String** |  |  |
| **created_at** | **Time** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LedgerLineResponse.new(
  id: null,
  kind: null,
  delta: null,
  credits_used: null,
  plan: null,
  amount: null,
  currency: null,
  product: null,
  sku: null,
  ref: null,
  created_at: null
)
```

