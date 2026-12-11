# # ResolveResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** | The search&#39;s id. |
**status** | **string** | &#x60;complete&#x60;: every link has its address, or none to find. &#x60;pending&#x60;: the links are queued and resolve in the background, one by one: the first in about a second, all of a page&#39;s in 40-75 s; read them with &#x60;GET /v1/resolve/{id}&#x60; after &#x60;retry_after&#x60;. &#x60;not_requested&#x60; (GET only): no &#x60;POST /v1/resolve&#x60; was made for these links. Known values: &#x60;complete&#x60;, &#x60;pending&#x60;, &#x60;not_requested&#x60;; new ones may be added. |
**retry_after** | **int** |  | [optional]
**links** | [**\ScrapeBeaver\Model\ResolvedLink[]**](ResolvedLink.md) |  |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
