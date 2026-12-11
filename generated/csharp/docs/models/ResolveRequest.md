# ScrapeBeaver.Model.ResolveRequest
`POST /v1/resolve`: a search's /goto links, resolved once Google lets them through.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** | The search&#39;s &#x60;search_metadata.id&#x60;. | 
**Links** | **List&lt;string&gt;** |  | [optional] 
**Wait** | **bool** | False (the default): the call answers at once, with the links found so far, and the rest resolve in the background; read them with &#x60;GET /v1/resolve/{id}&#x60; after &#x60;retry_after&#x60;. True: the call is held until they are resolved, for 40 s at most, and then answers what is there. | [optional] [default to false]

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

