

# SearchResponse

Shaped after the block layout callers already know from comparable SERP APIs.  Blocks Google did not put on the page are omitted rather than returned empty, so a caller can tell \"not present\" from \"present and empty\".

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**searchMetadata** | [**SearchMetadata**](SearchMetadata.md) |  |  |
|**searchParameters** | [**SearchParameters**](SearchParameters.md) |  |  |
|**searchInformation** | [**SearchInformation**](SearchInformation.md) |  |  |
|**organicResults** | [**List&lt;OrganicResult&gt;**](OrganicResult.md) |  |  |
|**organicSuccess** | **Boolean** |  |  |
|**pagination** | [**Pagination**](Pagination.md) |  |  |
|**knowledgeGraph** | [**KnowledgeGraphResponse**](KnowledgeGraphResponse.md) |  |  [optional] |
|**aiOverview** | [**AiOverviewResponse**](AiOverviewResponse.md) |  |  [optional] |
|**relatedQuestions** | [**List&lt;RelatedQuestionResponse&gt;**](RelatedQuestionResponse.md) |  |  [optional] |
|**relatedSearches** | [**List&lt;RelatedSearchResponse&gt;**](RelatedSearchResponse.md) |  |  [optional] |
|**localResults** | [**List&lt;LocalResultResponse&gt;**](LocalResultResponse.md) |  |  [optional] |
|**ads** | [**List&lt;AdResponse&gt;**](AdResponse.md) |  |  [optional] |
|**html** | **String** |  |  [optional] |
|**error** | **String** |  |  [optional] |



