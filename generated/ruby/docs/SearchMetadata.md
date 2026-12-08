# ScrapeBeaver::SearchMetadata

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  |  |
| **status** | **String** |  |  |
| **verdict** | **String** |  |  |
| **total_time_taken** | **Float** |  |  |
| **cached** | **Boolean** |  | [optional] |
| **links_pending** | **Integer** |  | [optional] |
| **resolve_after** | **Integer** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::SearchMetadata.new(
  id: null,
  status: null,
  verdict: null,
  total_time_taken: null,
  cached: null,
  links_pending: null,
  resolve_after: null
)
```

