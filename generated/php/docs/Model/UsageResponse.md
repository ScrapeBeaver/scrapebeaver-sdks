# # UsageResponse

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
**period** | **object** | The period the figures cover, as it was resolved. A day older than the journal is kept as one total: it counts whole in the period that holds its 00:00 UTC, so a period with its edges at midnight is exact. |
**products** | [**\ScrapeBeaver\Model\ProductFigures[]**](ProductFigures.md) | Requests, successes and credits per product, for the days the journal still holds: an older day is kept per tier only. | [optional]
**tiers** | [**array<string,\ScrapeBeaver\Model\Figures>**](Figures.md) | The same figures per tier, as &#x60;/v1/search/limits&#x60; names the tiers. |
**keys** | [**\ScrapeBeaver\Model\KeyFigures[]**](KeyFigures.md) | The same figures per key of the client; an idle key has zeros. |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
