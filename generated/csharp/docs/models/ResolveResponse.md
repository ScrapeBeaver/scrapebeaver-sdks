# ScrapeBeaver.Model.ResolveResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** | The search&#39;s id. | 
**Status** | **string** | &#x60;complete&#x60;: every link has its address, or none to find. &#x60;pending&#x60;: the links are queued and resolve in the background, one by one: the first in about a second, all of a page&#39;s in 40-75 s; read them with &#x60;GET /v1/resolve/{id}&#x60; after &#x60;retry_after&#x60;. &#x60;not_requested&#x60; (GET only): no &#x60;POST /v1/resolve&#x60; was made for these links. Known values: &#x60;complete&#x60;, &#x60;pending&#x60;, &#x60;not_requested&#x60;; new ones may be added. | 
**Links** | [**List&lt;ResolvedLink&gt;**](ResolvedLink.md) |  | 
**RetryAfter** | **int** |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

