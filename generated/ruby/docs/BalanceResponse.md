# ScrapeBeaver::BalanceResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **paid** | **Integer** | Paid credits left, not counting reserved ones; below zero after a refund. |  |
| **reserved** | **Integer** | Held for work that has not finished. |  |
| **monthly_allowance** | **Integer** |  |  |
| **month_used** | **Integer** | Credits reserved or spent this UTC month, paid ones included. |  |
| **available** | **Integer** |  |  |
| **month_renews_at** | **Time** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::BalanceResponse.new(
  paid: null,
  reserved: null,
  monthly_allowance: null,
  month_used: null,
  available: null,
  month_renews_at: null
)
```

