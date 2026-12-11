# # AiOverviewRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**query** | **string** | What to ask Google. |
**country** | **string** |  | [optional]
**locale** | **string** | The page&#39;s language (&#x60;hl&#x60;). Google writes overviews in some languages and countries only. | [optional]
**uule** | **string** | Ask as if from this place: a Google UULE, as on &#x60;/v1/search/light&#x60;. | [optional]
**max_attempts** | **int** |  | [optional]
**request_id** | **string** | Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one, or after another endpoint answered it, it is refused with 409. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
