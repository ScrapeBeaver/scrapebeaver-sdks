# ScrapeBeaver::LlmRate

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **limit** | **Integer** | Tasks the account may submit in any 60 s. |  |
| **used** | **Integer** | Tasks it submitted in the last 60 s. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmRate.new(
  limit: null,
  used: null
)
```

