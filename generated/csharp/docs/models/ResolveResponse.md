# ScrapeBeaver.Model.ResolveResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** | The search&#39;s id. | 
**Status** | **string** | &#x60;complete&#x60;: every link has its address, or none to find. &#x60;partial&#x60;: some ran out of time; call again after &#x60;retry_after&#x60; and only those are asked. &#x60;pending&#x60;: Google does not let the search&#39;s links through yet; nothing was asked, call again after &#x60;retry_after&#x60;. | 
**Links** | [**List&lt;ResolvedLink&gt;**](ResolvedLink.md) |  | 
**RetryAfter** | **int** |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

