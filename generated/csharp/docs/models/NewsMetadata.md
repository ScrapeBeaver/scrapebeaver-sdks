# ScrapeBeaver.Model.NewsMetadata

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** | The service&#39;s id of this request. | 
**Status** | **string** | &#x60;Success&#x60; or &#x60;Failed&#x60;. | 
**Verdict** | **string** | &#x60;ok&#x60;: articles. Anything else comes with status 502 and says what stood in the page&#39;s place; &#x60;empty&#x60; is a results page with no article read from it, which is also what a query Google has no news for ends as. | 
**TotalTimeTaken** | **decimal** | Seconds the request took, as the request that asked Google ran. | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

