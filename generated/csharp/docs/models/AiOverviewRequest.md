# ScrapeBeaver.Model.AiOverviewRequest
What `/v1/search/ai-overview` takes: a query, and where it is asked from.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Query** | **string** | What to ask Google. | 
**Country** | **string** |  | [optional] 
**Locale** | **string** | The page&#39;s language (&#x60;hl&#x60;). Google writes overviews in some languages and countries only. | [optional] 
**Uule** | **string** | Ask as if from this place: a Google UULE, as on &#x60;/v1/search/light&#x60;. | [optional] 
**MaxAttempts** | **int** |  | [optional] 
**RequestId** | **string** | Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one, or after another endpoint answered it, it is refused with 409. | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

