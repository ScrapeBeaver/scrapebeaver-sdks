# ScrapeBeaver::NewsSearchRequest

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **query** | **String** | What to look for in the news. |  |
| **country** | **String** | The country the news is for (&#x60;gl&#x60;), as two letters. | [optional] |
| **locale** | **String** | The language of the page (&#x60;hl&#x60;). An article&#39;s &#x60;date&#x60; is worded in it. | [optional] |
| **time_range** | **String** | Only articles from the past day, week, month or year. Omitted: any time. | [optional] |
| **safe** | **String** | Safe search. Omitted or &#x60;off&#x60;: unfiltered. | [optional] |
| **start** | **Integer** | Offset of the first article: 0 or omitted is the first page, 10 the second. Each page is a request of its own; the answer&#39;s &#x60;pagination.next_start&#x60; is the value for the next one. | [optional] |
| **format** | **String** | What an answered request returns. &#x60;json&#x60;: the articles. &#x60;html&#x60;: Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers. &#x60;both&#x60;: the articles with the page added as &#x60;html&#x60;. The page comes only with the request that asked Google: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). | [optional][default to &#39;json&#39;] |
| **max_attempts** | **Integer** | How many times Google is asked at most, each through another session. | [optional] |
| **request_id** | **String** | Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another &#x60;query&#x60;, &#x60;country&#x60;, &#x60;locale&#x60;, &#x60;time_range&#x60;, &#x60;safe&#x60; or &#x60;start&#x60;, or another endpoint) it is refused with 409. Use a new one for every page. | [optional] |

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

