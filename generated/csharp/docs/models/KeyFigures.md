# ScrapeBeaver.Model.KeyFigures

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Searches** | **int** | Searches made. | 
**Succeeded** | **int** | Searches that returned a page of results. | 
**Failed** | **int** | Searches that returned no results: CAPTCHA, no profile, timeout. | 
**Attempts** | **int** | Physical attempts behind those searches, retries included. | 
**BandwidthBytes** | **int** | Bytes received from Google for them. | 
**Prefix** | **string** | The key&#39;s first characters, as &#x60;keys list&#x60; shows them. | 
**Label** | **string** | The key&#39;s label, given when it was issued. | 
**SuccessRate** | **decimal** |  | 
**Credits** | **int** | Credits those searches cost: each one that succeeded, its endpoint&#39;s number. | [optional] [default to 0]

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

