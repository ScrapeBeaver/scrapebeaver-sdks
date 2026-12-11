# # LlmUsageResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tasks** | **int** | Tasks created in the period. |
**answers** | **int** | Completed with an answer. |
**failed** | **int** | Failed or expired. |
**cancelled** | **int** |  |
**in_progress** | **int** | Queued or running. |
**queued** | **int** |  |
**running** | **int** |  |
**credits** | **int** | Credits charged for them. |
**period** | [**\ScrapeBeaver\Model\LlmUsagePeriod**](LlmUsagePeriod.md) |  |
**success_rate** | **float** |  |
**timing** | [**\ScrapeBeaver\Model\LlmTiming**](LlmTiming.md) |  |
**engines** | [**\ScrapeBeaver\Model\LlmEngineUsage[]**](LlmEngineUsage.md) |  |
**keys** | [**\ScrapeBeaver\Model\LlmKeyUsage[]**](LlmKeyUsage.md) |  |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
