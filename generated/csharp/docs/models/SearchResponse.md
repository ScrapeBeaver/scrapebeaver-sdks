# ScrapeBeaver.Model.SearchResponse
Shaped after the block layout callers already know from comparable SERP APIs.  Blocks Google did not put on the page are omitted rather than returned empty, so a caller can tell \"not present\" from \"present and empty\".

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

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

