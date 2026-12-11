# ScrapeBeaver::AiOverviewRequest

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **query** | **String** | What to ask Google. |  |
| **country** | **String** |  | [optional] |
| **locale** | **String** | The page&#39;s language (&#x60;hl&#x60;). Google writes overviews in some languages and countries only. | [optional] |
| **uule** | **String** | Ask as if from this place: a Google UULE, as on &#x60;/v1/search/light&#x60;. | [optional] |
| **max_attempts** | **Integer** |  | [optional] |
| **request_id** | **String** | Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one, or after another endpoint answered it, it is refused with 409. | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::AiOverviewRequest.new(
  query: null,
  country: null,
  locale: null,
  uule: null,
  max_attempts: null,
  request_id: null
)
```

