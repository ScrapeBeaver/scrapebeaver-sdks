# ScrapeBeaver.Model.UsageResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Searches** | **int** | Searches made. | 
**Succeeded** | **int** | Searches that returned a page of results. | 
**Failed** | **int** | Searches that returned no results: CAPTCHA, no profile, timeout. | 
**Attempts** | **int** | Physical attempts behind those searches, retries included. | 
**BandwidthBytes** | **int** | Bytes received from Google for them. | 
**Period** | **Object** | The period the figures cover, as it was resolved. A day older than the journal is kept as one total: it counts whole in the period that holds its 00:00 UTC, so a period with its edges at midnight is exact. | 
**Tiers** | [**Dictionary&lt;string, Figures&gt;**](Figures.md) | The same figures per tier, as &#x60;/v1/search/limits&#x60; names the tiers. | 
**Keys** | [**List&lt;KeyFigures&gt;**](KeyFigures.md) | The same figures per key of the client; an idle key has zeros. | 
**SuccessRate** | **decimal** |  | 
**Credits** | **int** | Credits those searches cost: each one that succeeded, its endpoint&#39;s number. | [optional] [default to 0]
**Products** | [**List&lt;ProductFigures&gt;**](ProductFigures.md) | Requests, successes and credits per product, for the days the journal still holds: an older day is kept per tier only. | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

