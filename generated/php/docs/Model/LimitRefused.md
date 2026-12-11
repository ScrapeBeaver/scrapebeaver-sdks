# # LimitRefused

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**detail** | **string** |  |
**limit** | **string** | &#x60;concurrency&#x60;: too many searches in flight. &#x60;rate&#x60;: too many started per minute. &#x60;monthly&#x60;: the plan&#39;s searches this month are used; &#x60;retry_after&#x60; runs to the next month. Known values: &#x60;concurrency&#x60;, &#x60;rate&#x60;, &#x60;monthly&#x60;; new ones may be added. |
**allowed** | **int** | The limit&#39;s value: searches in flight, searches started per minute, or searches a month. |
**retry_after** | **int** | Seconds to wait; the same number as the &#x60;Retry-After&#x60; header. |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
