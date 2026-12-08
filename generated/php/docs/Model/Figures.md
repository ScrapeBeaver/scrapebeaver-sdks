# # Figures

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**searches** | **int** | Searches made. |
**succeeded** | **int** | Searches that returned a page of results. |
**failed** | **int** | Searches that returned no results: CAPTCHA, no profile, timeout. |
**success_rate** | **float** |  |
**credits** | **int** | Credits those searches cost: each one that succeeded, its endpoint&#39;s number. | [optional] [default to 0]
**attempts** | **int** | Physical attempts behind those searches, retries included. |
**bandwidth_bytes** | **int** | Bytes received from Google for them. |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
