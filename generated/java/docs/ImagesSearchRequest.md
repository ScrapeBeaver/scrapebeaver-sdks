

# ImagesSearchRequest

What a caller may ask of Google Images. The tab's first page, about a hundred images: it has no `start`, since Google loads what follows as a browser scrolls, and not by an address.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**query** | **String** | What to look for. |  |
|**country** | **String** |  |  [optional] |
|**locale** | **String** |  |  [optional] |
|**timeRange** | [**TimeRangeEnum**](#TimeRangeEnum) |  |  [optional] |
|**safe** | [**SafeEnum**](#SafeEnum) |  |  [optional] |
|**format** | [**FormatEnum**](#FormatEnum) | What an answered request returns. &#x60;json&#x60;: the results. &#x60;html&#x60;: Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers. &#x60;both&#x60;: the results with the page added as &#x60;html&#x60;. The page comes only with the request that asked Google: it is not stored, so a repeated &#x60;request_id&#x60; is answered without it (&#x60;both&#x60;) or refused with 409 (&#x60;html&#x60;). |  [optional] |
|**maxAttempts** | **Integer** |  |  [optional] |
|**requestId** | **String** |  |  [optional] |



## Enum: TimeRangeEnum

| Name | Value |
|---- | -----|
| DAY | &quot;day&quot; |
| WEEK | &quot;week&quot; |
| MONTH | &quot;month&quot; |
| YEAR | &quot;year&quot; |



## Enum: SafeEnum

| Name | Value |
|---- | -----|
| OFF | &quot;off&quot; |
| MODERATE | &quot;moderate&quot; |
| STRICT | &quot;strict&quot; |



## Enum: FormatEnum

| Name | Value |
|---- | -----|
| JSON | &quot;json&quot; |
| HTML | &quot;html&quot; |
| BOTH | &quot;both&quot; |



