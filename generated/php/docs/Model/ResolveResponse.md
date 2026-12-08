# # ResolveResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** | The search&#39;s id. |
**status** | **string** | &#x60;complete&#x60;: every link has its address, or none to find. &#x60;partial&#x60;: some ran out of time; call again after &#x60;retry_after&#x60; and only those are asked. &#x60;pending&#x60;: Google does not let the search&#39;s links through yet; nothing was asked, call again after &#x60;retry_after&#x60;. |
**retry_after** | **int** |  | [optional]
**links** | [**\ScrapeBeaver\Model\ResolvedLink[]**](ResolvedLink.md) |  |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
