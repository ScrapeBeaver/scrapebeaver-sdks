# ScrapeBeaver::LightSearchResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **search_metadata** | [**SearchMetadata**](SearchMetadata.md) |  |  |
| **search_parameters** | [**SearchParameters**](SearchParameters.md) |  |  |
| **search_information** | [**SearchInformation**](SearchInformation.md) |  |  |
| **organic_results** | [**Array&lt;OrganicResult&gt;**](OrganicResult.md) |  |  |
| **organic_success** | **Boolean** |  |  |
| **pagination** | [**Pagination**](Pagination.md) |  |  |
| **knowledge_graph** | [**KnowledgeGraphResponse**](KnowledgeGraphResponse.md) |  | [optional] |
| **ai_overview** | [**AiOverviewResponse**](AiOverviewResponse.md) |  | [optional] |
| **related_questions** | [**Array&lt;RelatedQuestionResponse&gt;**](RelatedQuestionResponse.md) |  | [optional] |
| **related_searches** | [**Array&lt;RelatedSearchResponse&gt;**](RelatedSearchResponse.md) |  | [optional] |
| **local_results** | [**Array&lt;LocalResultResponse&gt;**](LocalResultResponse.md) |  | [optional] |
| **ads** | [**Array&lt;AdResponse&gt;**](AdResponse.md) |  | [optional] |
| **html** | **String** |  | [optional] |
| **error** | **String** |  | [optional] |
| **pages** | [**Array&lt;SearchResponse&gt;**](SearchResponse.md) |  | [optional] |
| **pages_stopped** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LightSearchResponse.new(
  search_metadata: null,
  search_parameters: null,
  search_information: null,
  organic_results: null,
  organic_success: null,
  pagination: null,
  knowledge_graph: null,
  ai_overview: null,
  related_questions: null,
  related_searches: null,
  local_results: null,
  ads: null,
  html: null,
  error: null,
  pages: null,
  pages_stopped: null
)
```

