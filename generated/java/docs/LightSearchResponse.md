

# LightSearchResponse

What `/v1/search/light` answers: one page, and with `pages` above 1 every page the call served.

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
|**pages** | [**List&lt;SearchResponse&gt;**](SearchResponse.md) |  |  [optional] |
|**pagesStopped** | **String** |  |  [optional] |



