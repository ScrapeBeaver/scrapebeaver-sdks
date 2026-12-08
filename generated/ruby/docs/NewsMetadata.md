# ScrapeBeaver::NewsMetadata

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | The service&#39;s id of this request. |  |
| **status** | **String** | &#x60;Success&#x60; or &#x60;Failed&#x60;. |  |
| **verdict** | **String** | &#x60;ok&#x60;: articles. Anything else comes with status 502 and says what stood in the page&#39;s place; &#x60;empty&#x60; is a results page with no article read from it, which is also what a query Google has no news for ends as. |  |
| **total_time_taken** | **Float** | Seconds the request took, as the request that asked Google ran. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::NewsMetadata.new(
  id: null,
  status: null,
  verdict: null,
  total_time_taken: null
)
```

