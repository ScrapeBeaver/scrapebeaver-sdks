# ScrapeBeaver.Model.LlmTaskRequest
No `country` yet: every task is asked from the engine's one country (EnginePolicy.country). An optional field can be added later without breaking anyone; sending one now is refused (extra fields are).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Prompt** | **string** |  | 
**Tag** | **string** |  | [optional] 
**WaitSeconds** | **int** |  | [optional] [default to 0]
**DeadlineSeconds** | **int** |  | [optional] [default to 86400]

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

