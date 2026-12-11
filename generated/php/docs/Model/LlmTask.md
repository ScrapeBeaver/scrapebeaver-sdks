# # LlmTask

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** |  |
**engine** | **string** |  |
**country** | **string** |  |
**prompt** | **string** |  |
**tag** | **string** |  |
**status** | **string** | Known values: &#x60;queued&#x60;, &#x60;running&#x60;, &#x60;completed&#x60;, &#x60;failed&#x60;, &#x60;expired&#x60;, &#x60;cancelled&#x60;; new ones may be added. |
**outcome** | **string** | Known values: &#x60;answer&#x60;, &#x60;refused&#x60;, &#x60;empty&#x60;, &#x60;blocked&#x60;, &#x60;unavailable&#x60;, &#x60;timeout&#x60;, &#x60;error&#x60;; new ones may be added. |
**created_at** | **\DateTime** |  |
**completed_at** | **\DateTime** |  |
**answer** | [**\ScrapeBeaver\Model\LlmAnswer**](LlmAnswer.md) |  |
**sources** | [**\ScrapeBeaver\Model\LlmSource[]**](LlmSource.md) |  |
**credits_charged** | **int** |  |
**receipt** | [**\ScrapeBeaver\Model\LlmReceipt**](LlmReceipt.md) |  |
**error** | [**\ScrapeBeaver\Model\LlmTaskError**](LlmTaskError.md) |  |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
