# ScrapeBeaver.Model.LlmUsageTask

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** |  | 
**Engine** | **string** |  | 
**Country** | **string** |  | 
**KeyId** | **string** |  | 
**Prompt** | **string** |  | 
**Status** | **string** | Known values: &#x60;queued&#x60;, &#x60;running&#x60;, &#x60;completed&#x60;, &#x60;failed&#x60;, &#x60;expired&#x60;, &#x60;cancelled&#x60;; new ones may be added. | 
**CreditsCharged** | **int** |  | 
**CreatedAt** | **DateTime** |  | 
**DeadlineAt** | **DateTime** |  | 
**Attempts** | **int** |  | 
**Tag** | **string** |  | 
**Outcome** | **string** |  | 
**ErrorCode** | **string** |  | 
**StartedAt** | **DateTime** |  | 
**CompletedAt** | **DateTime** |  | 
**QueueSeconds** | **decimal** |  | 
**RunSeconds** | **decimal** |  | 
**TotalSeconds** | **decimal** |  | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

