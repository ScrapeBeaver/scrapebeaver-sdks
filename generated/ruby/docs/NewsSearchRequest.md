# ScrapeBeaver::NewsSearchRequest

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **query** | **String** | What to look for in the news. |  |
| **country** | **String** |  | [optional] |
| **locale** | **String** |  | [optional] |
| **time_range** | **String** |  | [optional] |
| **safe** | **String** |  | [optional] |
| **start** | **Integer** |  | [optional] |
| **format** | **String** | What an answered request returns. &#x60;json&#x60;: the articles. &#x60;html&#x60;: Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers. &#x60;both&#x60;: the articles with the page added as &#x60;html&#x60;. The page comes only with the request that asked Google: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). | [optional][default to &#39;json&#39;] |
| **max_attempts** | **Integer** |  | [optional] |
| **request_id** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::NewsSearchRequest.new(
  query: null,
  country: null,
  locale: null,
  time_range: null,
  safe: null,
  start: null,
  format: null,
  max_attempts: null,
  request_id: null
)
```

