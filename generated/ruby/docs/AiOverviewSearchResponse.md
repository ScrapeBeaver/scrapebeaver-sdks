# ScrapeBeaver::AiOverviewSearchResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **search_metadata** | [**SearchMetadata**](SearchMetadata.md) |  |  |
| **search_parameters** | [**SearchParameters**](SearchParameters.md) |  |  |
| **ai_overview** | [**AiOverviewResponse**](AiOverviewResponse.md) |  | [optional] |
| **ai_state** | **String** |  | [optional] |
| **error** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::AiOverviewSearchResponse.new(
  search_metadata: null,
  search_parameters: null,
  ai_overview: null,
  ai_state: null,
  error: null
)
```

