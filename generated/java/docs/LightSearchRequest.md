

# LightSearchRequest

What `/v1/search/light` takes: the shared body, and several pages of a search in one call.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**query** | **String** | What to search for. Or &#x60;url&#x60;. |  [optional] |
|**url** | **String** | Your own Google results URL, fetched as given (on its host&#39;s &#x60;www.&#x60;), instead of &#x60;query&#x60;: https, a Google host, the path &#x60;/search&#x60;, a &#x60;q&#x60;, and the full results page (no &#x60;tbm&#x60;, no &#x60;udm&#x60; but 0). &#x60;start&#x60; and &#x60;uule&#x60; in it follow the rules of the fields. Not together with &#x60;query&#x60;, &#x60;country&#x60;, &#x60;locale&#x60;, &#x60;num&#x60;, &#x60;start&#x60;, &#x60;safe&#x60;, &#x60;time_range&#x60; or &#x60;uule&#x60;: the URL carries them. |  [optional] |
|**engine** | **String** |  |  [optional] |
|**country** | **String** |  |  [optional] |
|**locale** | **String** |  |  [optional] |
|**device** | [**DeviceEnum**](#DeviceEnum) | &#x60;mobile&#x60;: the page Google serves an Android phone; &#x60;iphone&#x60; and &#x60;ipad&#x60;: the page Safari on an iPhone or an iPad gets. On &#x60;/v1/search/light&#x60; only; &#x60;/v1/search&#x60; refuses them with 422. Omitted or &#x60;desktop&#x60;: the desktop page. Pages 2 and on follow the same device&#39;s page 1. |  [optional] |
|**safe** | [**SafeEnum**](#SafeEnum) | Safe search. Omitted or &#x60;off&#x60;: unfiltered. Google has one filter, so &#x60;moderate&#x60; and &#x60;strict&#x60; both turn it on. |  [optional] |
|**timeRange** | [**TimeRangeEnum**](#TimeRangeEnum) | Only results from the past day, week, month or year. Omitted: any time. |  [optional] |
|**uule** | **String** | Search as if from this place: a Google UULE that names it (&#x60;w+CAIQICI…&#x60;: a postal code, a city, a state). Results, local ones above all, are Google&#39;s for that place, whatever address the request leaves from. A UULE of coordinates (&#x60;a+…&#x60;) is refused with 422: Google keeps a device location with the session. On &#x60;/v1/search/light&#x60; only; &#x60;/v1/search&#x60; refuses &#x60;uule&#x60; with 422. |  [optional] |
|**num** | **Integer** | Passed to Google as it is. Google decides the page size and returns about ten results. |  [optional] |
|**start** | **Integer** | Offset of the first result: 0 or omitted is the first page, 10 the second, up to 190 (page 20). Each page is a request of its own; the answer&#39;s &#x60;pagination.next_start&#x60; is the value for the next one. |  [optional] |
|**format** | [**FormatEnum**](#FormatEnum) | What an answered search returns. &#x60;json&#x60;: the parsed results. &#x60;html&#x60;: the page itself as &#x60;text/html&#x60;, with the search&#39;s id (&#x60;search_metadata.id&#x60;), its verdict and its count of asks in the &#x60;X-Search-Id&#x60;, &#x60;X-Verdict&#x60; and &#x60;X-Attempts&#x60; headers. &#x60;both&#x60;: the results with the page added as &#x60;html&#x60;. The page comes only with the request that searched: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). |  [optional] |
|**aiOverview** | **Boolean** | Also get the AI Overview where Google loads it after the page. An overview that is in the page is always returned, with its sources, and costs nothing. Where Google loads it afterwards, this asks for it too, which can add a few seconds; a search whose overview cannot be had still returns its results. First page only. On &#x60;/v1/search/light&#x60; only; &#x60;/v1/search&#x60; refuses it with 422. Not with &#x60;format: \&quot;html\&quot;&#x60;, whose answer is the page itself. |  [optional] |
|**maxAttempts** | **Integer** |  |  [optional] |
|**requestId** | **String** | Your id for this request. Sent again for the same search it is answered from what is stored; sent again for a different one (another &#x60;start&#x60;, &#x60;query&#x60;, &#x60;url&#x60;, &#x60;country&#x60;, &#x60;locale&#x60;, &#x60;device&#x60;, &#x60;num&#x60;, &#x60;safe&#x60;, &#x60;time_range&#x60; or &#x60;uule&#x60;) it is refused with 409. Use a new one for every page. |  [optional] |
|**pages** | **Integer** | Pages 1..&#x60;pages&#x60; in one call, asked one after another, each through the Google session (cookies and exit) that served the page before it and by that page&#39;s own next-page link, so the pages are one set of results. A page asked by a separate call reaches the same session only while it is held for it (10 s). The call stops at the first page that does not come back, and starts no page past 12 s, answering with the pages it has: in &#x60;pages&#x60;, with &#x60;pages_stopped&#x60; saying why fewer came. Each page is a search of its own: its own &#x60;search_metadata.id&#x60;, counted as one. From page 1 (no &#x60;start&#x60;), not with &#x60;url&#x60;, and with &#x60;format&#x60; &#x60;json&#x60; or &#x60;both&#x60;. With &#x60;request_id&#x60;, page n is stored under &#x60;&lt;request_id&gt;:p&lt;n&gt;&#x60;. |  [optional] |



## Enum: DeviceEnum

| Name | Value |
|---- | -----|
| DESKTOP | &quot;desktop&quot; |
| MOBILE | &quot;mobile&quot; |
| IPHONE | &quot;iphone&quot; |
| IPAD | &quot;ipad&quot; |



## Enum: SafeEnum

| Name | Value |
|---- | -----|
| OFF | &quot;off&quot; |
| MODERATE | &quot;moderate&quot; |
| STRICT | &quot;strict&quot; |



## Enum: TimeRangeEnum

| Name | Value |
|---- | -----|
| DAY | &quot;day&quot; |
| WEEK | &quot;week&quot; |
| MONTH | &quot;month&quot; |
| YEAR | &quot;year&quot; |



## Enum: FormatEnum

| Name | Value |
|---- | -----|
| JSON | &quot;json&quot; |
| HTML | &quot;html&quot; |
| BOTH | &quot;both&quot; |



