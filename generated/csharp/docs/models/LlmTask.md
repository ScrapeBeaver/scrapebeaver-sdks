# ScrapeBeaver.Model.LlmTask

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** |  | 
**Engine** | **string** |  | 
**Country** | **string** |  | 
**Prompt** | **string** |  | 
**Status** | **string** | Known values: &#x60;queued&#x60;, &#x60;running&#x60;, &#x60;completed&#x60;, &#x60;failed&#x60;, &#x60;expired&#x60;, &#x60;cancelled&#x60;; new ones may be added. | 
**CreatedAt** | **DateTime** |  | 
**Sources** | [**List&lt;LlmSource&gt;**](LlmSource.md) |  | 
**CreditsCharged** | **int** |  | 
**Tag** | **string** |  | 
**Outcome** | **string** | Known values: &#x60;answer&#x60;, &#x60;refused&#x60;, &#x60;empty&#x60;, &#x60;blocked&#x60;, &#x60;unavailable&#x60;, &#x60;timeout&#x60;, &#x60;error&#x60;; new ones may be added. | 
**CompletedAt** | **DateTime** |  | 
**Answer** | [**LlmAnswer**](LlmAnswer.md) |  | 
**Receipt** | [**LlmReceipt**](LlmReceipt.md) |  | 
**Error** | [**LlmTaskError**](LlmTaskError.md) |  | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

