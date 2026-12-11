# ScrapeBeaver.Model.ResolveRequest
`POST /v1/resolve`: a search's /goto links, resolved once Google lets them through.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** | The search&#39;s &#x60;search_metadata.id&#x60;. | 
**Links** | **List&lt;string&gt;** | At most 50 of the search&#39;s &#x60;/goto&#x60; links, each exactly as the search returned it in &#x60;link&#x60;. Without it, every link of the search that came as a &#x60;/goto&#x60;, up to 50, in the search&#39;s order. | [optional] 
**Wait** | **bool** | False (the default): the call answers at once, with the links found so far, and the rest resolve in the background; read them with &#x60;GET /v1/resolve/{id}&#x60; after &#x60;retry_after&#x60;. True: the call is held until they are resolved, for 40 s at most, and then answers what is there. | [optional] [default to false]

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

