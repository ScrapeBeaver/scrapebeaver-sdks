# ScrapeBeaver::ImagesSearchResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **search_metadata** | [**PageMetadata**](PageMetadata.md) |  |  |
| **search_parameters** | [**ImagesParameters**](ImagesParameters.md) |  |  |
| **image_results** | [**Array&lt;ImageItem&gt;**](ImageItem.md) |  |  |
| **html** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ImagesSearchResponse.new(
  search_metadata: null,
  search_parameters: null,
  image_results: null,
  html: null
)
```

