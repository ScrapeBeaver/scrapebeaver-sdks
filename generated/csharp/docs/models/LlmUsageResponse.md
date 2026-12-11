# ScrapeBeaver.Model.LlmUsageResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Tasks** | **int** | Tasks created in the period. | 
**Answers** | **int** | Completed with an answer. | 
**Failed** | **int** | Failed or expired. | 
**Cancelled** | **int** |  | 
**InProgress** | **int** | Queued or running. | 
**Queued** | **int** |  | 
**Running** | **int** |  | 
**Credits** | **int** | Credits charged for them. | 
**Period** | [**LlmUsagePeriod**](LlmUsagePeriod.md) |  | 
**Timing** | [**LlmTiming**](LlmTiming.md) |  | 
**Engines** | [**List&lt;LlmEngineUsage&gt;**](LlmEngineUsage.md) |  | 
**Keys** | [**List&lt;LlmKeyUsage&gt;**](LlmKeyUsage.md) |  | 
**SuccessRate** | **decimal** |  | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

