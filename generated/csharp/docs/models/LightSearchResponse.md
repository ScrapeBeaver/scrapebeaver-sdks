# ScrapeBeaver.Model.LightSearchResponse
What `/v1/search/light` answers: one page, and with `pages` above 1 every page the call served.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**SearchMetadata** | [**SearchMetadata**](SearchMetadata.md) |  | 
**SearchParameters** | [**SearchParameters**](SearchParameters.md) |  | 
**SearchInformation** | [**SearchInformation**](SearchInformation.md) |  | 
**OrganicResults** | [**List&lt;OrganicResult&gt;**](OrganicResult.md) |  | 
**OrganicSuccess** | **bool** |  | 
**Pagination** | [**Pagination**](Pagination.md) |  | 
**KnowledgeGraph** | [**KnowledgeGraphResponse**](KnowledgeGraphResponse.md) |  | [optional] 
**AiOverview** | [**AiOverviewResponse**](AiOverviewResponse.md) |  | [optional] 
**RelatedQuestions** | [**List&lt;RelatedQuestionResponse&gt;**](RelatedQuestionResponse.md) |  | [optional] 
**RelatedSearches** | [**List&lt;RelatedSearchResponse&gt;**](RelatedSearchResponse.md) |  | [optional] 
**LocalResults** | [**List&lt;LocalResultResponse&gt;**](LocalResultResponse.md) |  | [optional] 
**Ads** | [**List&lt;AdResponse&gt;**](AdResponse.md) |  | [optional] 
**Html** | **string** |  | [optional] 
**Error** | **string** |  | [optional] 
**Pages** | [**List&lt;SearchResponse&gt;**](SearchResponse.md) |  | [optional] 
**PagesStopped** | **string** |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

