# # VideosSearchRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**query** | **string** | What to look for. |
**country** | **string** | The country the results are for (&#x60;gl&#x60;), two letters. | [optional]
**locale** | **string** | The page&#39;s language (&#x60;hl&#x60;). | [optional]
**time_range** | **string** | Only results from the past day, week, month or year. Omitted: any time. | [optional]
**safe** | **string** | Safe search. Omitted or &#x60;off&#x60;: unfiltered. | [optional]
**format** | **string** | What an answered request returns. &#x60;json&#x60;: the results. &#x60;html&#x60;: Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers. &#x60;both&#x60;: the results with the page added as &#x60;html&#x60;. The page comes only with the request that asked Google: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). | [optional] [default to 'json']
**max_attempts** | **int** | How many times Google is asked at most, each through another session. | [optional]
**request_id** | **string** | Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one (another query, another parameter, another endpoint) it is refused with 409. Use a new one for every page. | [optional]
**start** | **int** | Offset of the first result: 0 or omitted is the first page, 10 the second. Each page is a request of its own; the answer&#39;s &#x60;pagination.next_start&#x60; is the value for the next one. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
