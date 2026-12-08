# ScrapeBeaver.Model.ImagesSearchRequest
What a caller may ask of Google Images. The tab's first page, about a hundred images: it has no `start`, since Google loads what follows as a browser scrolls, and not by an address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Query** | **string** | What to look for. | 
**Country** | **string** |  | [optional] 
**Locale** | **string** |  | [optional] 
**TimeRange** | **string** |  | [optional] 
**Safe** | **string** |  | [optional] 
**Format** | **string** | What an answered request returns. &#x60;json&#x60;: the results. &#x60;html&#x60;: Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers. &#x60;both&#x60;: the results with the page added as &#x60;html&#x60;. The page comes only with the request that asked Google: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). | [optional] [default to FormatEnum.Json]
**MaxAttempts** | **int** |  | [optional] 
**RequestId** | **string** |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

