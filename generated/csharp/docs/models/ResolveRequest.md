# ScrapeBeaver.Model.ResolveRequest
`POST /v1/resolve`: a search's /goto links, resolved once Google lets them through.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** | The search&#39;s &#x60;search_metadata.id&#x60;. | 
**Links** | **List&lt;string&gt;** |  | [optional] 
**Wait** | **bool** | Asked before Google lets the page&#39;s links through (about 150 s after the search): false answers &#x60;pending&#x60; at once, with &#x60;retry_after&#x60;; true holds the call open until then and resolves, so the call may take up to about 160 s. | [optional] [default to false]

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

