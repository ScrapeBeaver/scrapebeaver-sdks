# ScrapeBeaver::LlmEngineAvailability

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **engine** | **String** |  |  |
| **country** | **String** |  |  |
| **status** | **String** | Known values: &#x60;available&#x60;, &#x60;degraded&#x60;, &#x60;unavailable&#x60;; new ones may be added. |  |
| **price_credits** | **Integer** |  |  |
| **typical_seconds** | **Integer** |  |  |
| **sources** | **Boolean** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmEngineAvailability.new(
  engine: null,
  country: null,
  status: null,
  price_credits: null,
  typical_seconds: null,
  sources: null
)
```

