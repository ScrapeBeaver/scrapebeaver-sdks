# # NewsSearchRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**query** | **string** | What to look for in the news. |
**country** | **string** |  | [optional]
**locale** | **string** |  | [optional]
**time_range** | **string** |  | [optional]
**safe** | **string** |  | [optional]
**start** | **int** |  | [optional]
**format** | **string** | What an answered request returns. &#x60;json&#x60;: the articles. &#x60;html&#x60;: Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers. &#x60;both&#x60;: the articles with the page added as &#x60;html&#x60;. The page comes only with the request that asked Google: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). | [optional] [default to 'json']
**max_attempts** | **int** |  | [optional]
**request_id** | **string** |  | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
