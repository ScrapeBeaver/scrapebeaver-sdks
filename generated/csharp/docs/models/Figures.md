# ScrapeBeaver.Model.Figures
What was used over a period. A search is one request to a search endpoint (`/v1/search/light`, `/v1/search`), however many attempts it took; a repeated `request_id` and a request refused at the door are not searches.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Searches** | **int** | Searches made. | 
**Succeeded** | **int** | Searches that returned a page of results. | 
**Failed** | **int** | Searches that returned no results: CAPTCHA, no profile, timeout. | 
**Attempts** | **int** | Physical attempts behind those searches, retries included. | 
**BandwidthBytes** | **int** | Bytes received from Google for them. | 
**SuccessRate** | **decimal** |  | 
**Credits** | **int** | Credits those searches cost: each one that succeeded, its endpoint&#39;s number. | [optional] [default to 0]

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

