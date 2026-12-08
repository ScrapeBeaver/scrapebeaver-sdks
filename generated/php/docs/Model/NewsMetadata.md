# # NewsMetadata

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** | The service&#39;s id of this request. |
**status** | **string** | &#x60;Success&#x60; or &#x60;Failed&#x60;. |
**verdict** | **string** | &#x60;ok&#x60;: articles. Anything else comes with status 502 and says what stood in the page&#39;s place; &#x60;empty&#x60; is a results page with no article read from it, which is also what a query Google has no news for ends as. |
**total_time_taken** | **float** | Seconds the request took, as the request that asked Google ran. |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
