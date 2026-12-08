# ScrapeBeaver::VideosSearchResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **search_metadata** | [**PageMetadata**](PageMetadata.md) |  |  |
| **search_parameters** | [**VideosParameters**](VideosParameters.md) |  |  |
| **video_results** | [**Array&lt;VideoItem&gt;**](VideoItem.md) |  |  |
| **pagination** | [**TabPagination**](TabPagination.md) |  |  |
| **html** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::VideosSearchResponse.new(
  search_metadata: null,
  search_parameters: null,
  video_results: null,
  pagination: null,
  html: null
)
```

