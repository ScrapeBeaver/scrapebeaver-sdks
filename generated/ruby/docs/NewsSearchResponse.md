# ScrapeBeaver::NewsSearchResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **search_metadata** | [**NewsMetadata**](NewsMetadata.md) |  |  |
| **search_parameters** | [**NewsParameters**](NewsParameters.md) |  |  |
| **news_results** | [**Array&lt;NewsResult&gt;**](NewsResult.md) |  |  |
| **pagination** | [**NewsPagination**](NewsPagination.md) |  |  |
| **html** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::NewsSearchResponse.new(
  search_metadata: null,
  search_parameters: null,
  news_results: null,
  pagination: null,
  html: null
)
```

