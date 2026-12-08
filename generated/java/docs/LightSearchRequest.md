

# LightSearchRequest

What `/v1/search/light` takes: the shared body, and several pages of a search in one call.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**query** | **String** |  |  [optional] |
|**url** | **String** |  |  [optional] |
|**engine** | **String** |  |  [optional] |
|**country** | **String** |  |  [optional] |
|**locale** | **String** |  |  [optional] |
|**device** | [**DeviceEnum**](#DeviceEnum) |  |  [optional] |
|**safe** | [**SafeEnum**](#SafeEnum) |  |  [optional] |
|**timeRange** | [**TimeRangeEnum**](#TimeRangeEnum) |  |  [optional] |
|**uule** | **String** |  |  [optional] |
|**num** | **Integer** |  |  [optional] |
|**start** | **Integer** |  |  [optional] |
|**format** | [**FormatEnum**](#FormatEnum) | What an answered search returns. &#x60;json&#x60;: the parsed results. &#x60;html&#x60;: the page itself as &#x60;text/html&#x60;, with the search&#39;s id (&#x60;search_metadata.id&#x60;), its verdict and its count of asks in the &#x60;X-Search-Id&#x60;, &#x60;X-Verdict&#x60; and &#x60;X-Attempts&#x60; headers. &#x60;both&#x60;: the results with the page added as &#x60;html&#x60;. The page comes only with the request that searched: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). |  [optional] |
|**aiOverview** | **Boolean** | Also get the AI Overview where Google loads it after the page. An overview that is in the page is always returned, with its sources, and costs nothing. Where Google loads it afterwards, this asks for it too, which can add a few seconds; a search whose overview cannot be had still returns its results. First page only. On &#x60;/v1/search/light&#x60; only; &#x60;/v1/search&#x60; refuses it with 422. Not with &#x60;format: \&quot;html\&quot;&#x60;, whose answer is the page itself. |  [optional] |
|**maxAttempts** | **Integer** |  |  [optional] |
|**requestId** | **String** |  |  [optional] |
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



