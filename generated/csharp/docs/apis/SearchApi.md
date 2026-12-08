# ScrapeBeaver.Api.SearchApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**ResolveLinks**](SearchApi.md#resolvelinks) | **POST** /v1/resolve | Resolve pending links |
| [**Search**](SearchApi.md#search) | **POST** /v1/search/light | Google Search |
| [**SearchAiOverview**](SearchApi.md#searchaioverview) | **POST** /v1/search/ai-overview | Google AI Overview |
| [**SearchImages**](SearchApi.md#searchimages) | **POST** /v1/search/images | Google Images |
| [**SearchNews**](SearchApi.md#searchnews) | **POST** /v1/search/news | Google News |
| [**SearchVideos**](SearchApi.md#searchvideos) | **POST** /v1/search/videos | Google Videos |

<a id="resolvelinks"></a>
# **ResolveLinks**
> ResolveResponse ResolveLinks (ResolveRequest resolveRequest)

Resolve pending links

The addresses behind a search's `/goto` links.  Google lets a results page's `/goto` links through about 150 s after the search (the search's `search_metadata.resolve_after`). Called before, the answer is `pending` with `retry_after`, and nothing is asked; with `wait: true` the call is held open until then. Called after, each link is asked once, and the answer is `complete`, or `partial` when some ran out of time. An address found is kept with the search: a later call, and a repeat of the search's `request_id`, return it without asking Google again. Only links the search returned can be asked. Free: not counted as a search.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **resolveRequest** | [**ResolveRequest**](ResolveRequest.md) |  |  |

### Return type

[**ResolveResponse**](ResolveResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **404** | No search with this &#x60;id&#x60;. |  -  |
| **410** | The search ran too long ago (24 h by default): its links are no longer resolved. |  -  |
| **422** | A link the search did not return, more than 50 links, or a body that is not valid. |  -  |
| **429** | Too many &#x60;/v1/resolve&#x60; calls at once or a minute. |  -  |
| **503** | Links cannot be resolved on this service right now. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="search"></a>
# **Search**
> LightSearchResponse Search (LightSearchRequest lightSearchRequest)

Google Search

Google's results page for a query: organic results and Google's main blocks, as JSON, HTML or both. With `pages`, several pages of the search in one call.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **lightSearchRequest** | [**LightSearchRequest**](LightSearchRequest.md) |  |  |

### Return type

[**LightSearchResponse**](LightSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/html


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The results as JSON. For &#x60;format: \&quot;html\&quot;&#x60; the page itself as &#x60;text/html&#x60;, with what the JSON says of the search in headers: &#x60;X-Search-Id&#x60; (&#x60;search_metadata.id&#x60;) and &#x60;X-Verdict&#x60;; for &#x60;\&quot;both\&quot;&#x60; the JSON with the page added as &#x60;html&#x60;. |  -  |
| **409** | The &#x60;request_id&#x60; cannot be answered from what is stored under it: its first request is still running, it was already used for a different request (another page, another query), or the page was asked for (&#x60;format: \&quot;html\&quot;&#x60;) and the page of an answer is not stored. &#x60;detail&#x60; says which. |  -  |
| **402** | The account&#39;s paid credits are used (&#x60;limit: credits&#x60;). Nothing was searched; buying a plan in the dashboard brings them back. |  -  |
| **429** | The client is at one of its limits on this tier, or its plan&#39;s searches this month are used (&#x60;limit: monthly&#x60;). Nothing was searched; send it again after &#x60;Retry-After&#x60; seconds. |  -  |
| **503** | No capacity. With &#x60;Retry-After&#x60;: this process had no free search slot, nothing was started or stored, and the same request, with the same &#x60;request_id&#x60;, can be sent again after that many seconds. Without it, &#x60;detail&#x60; says what is missing (no ready profile, no renderer). |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="searchaioverview"></a>
# **SearchAiOverview**
> AiOverviewSearchResponse SearchAiOverview (AiOverviewRequest aiOverviewRequest)

Google AI Overview

The AI Overview of a search: the text Google writes above its results, with the pages it cites.  A light search asked for its overview, answered with that alone: where the overview is in the results page it is read from it, and where Google loads it after the page it is asked for too, which can add a few seconds. Google writes one for some queries only, so `ai_overview` is absent where it gave none; the request is counted as a search is either way (1 credit when the results page came), since the page was asked and read.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **aiOverviewRequest** | [**AiOverviewRequest**](AiOverviewRequest.md) |  |  |

### Return type

[**AiOverviewSearchResponse**](AiOverviewSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The overview as JSON; without &#x60;ai_overview&#x60; when Google gave none for the query. |  -  |
| **409** | The &#x60;request_id&#x60; cannot be answered from what is stored under it: its first request is still running, it was already used for a different request, or no overview answer is stored under it (another endpoint answered it). &#x60;detail&#x60; says which. |  -  |
| **402** | The account&#39;s paid credits are used (&#x60;limit: credits&#x60;). Nothing was searched; buying a plan in the dashboard brings them back. |  -  |
| **429** | The client is at one of its limits on this tier, or its plan&#39;s searches this month are used (&#x60;limit: monthly&#x60;). Nothing was searched; send it again after &#x60;Retry-After&#x60; seconds. |  -  |
| **503** | No capacity. With &#x60;Retry-After&#x60;: this process had no free search slot, nothing was started or stored, and the same request, with the same &#x60;request_id&#x60;, can be sent again after that many seconds. Without it, &#x60;detail&#x60; says what is missing (no ready profile, no renderer). |  -  |
| **502** | Google was asked and its page did not come. &#x60;search_metadata.verdict&#x60; says what stood in its place. Not counted against the plan. |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="searchimages"></a>
# **SearchImages**
> ImagesSearchResponse SearchImages (ImagesSearchRequest imagesSearchRequest)

Google Images

Google Images: the Images tab of a search, each image with its own address, its size, Google's small copy and the page it is on.  The tab's first page, about a hundred images, fetched with a plain request through one of the service's sessions. Counted on the account's limits, and against the plan for 2 credits when it answers with images (the page is several times a search's in size); a failed one costs nothing. A query Google has no images for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **imagesSearchRequest** | [**ImagesSearchRequest**](ImagesSearchRequest.md) |  |  |

### Return type

[**ImagesSearchResponse**](ImagesSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/html


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The images as JSON. For &#x60;format: \&quot;html\&quot;&#x60; Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers; for &#x60;\&quot;both\&quot;&#x60; the JSON with the page added as &#x60;html&#x60;. |  -  |
| **409** | The &#x60;request_id&#x60; cannot be answered from what is stored under it: its first request is still running, it was already used for a different request (another query, another endpoint), or the page was asked for (&#x60;format: \&quot;html\&quot;&#x60;) and the page of an answer is not stored. &#x60;detail&#x60; says which. |  -  |
| **402** | The account&#39;s paid credits are used (&#x60;limit: credits&#x60;). Nothing was asked; buying a plan in the dashboard brings them back. |  -  |
| **429** | The client is at one of its account&#39;s limits, or its plan&#39;s credits this month are used (&#x60;limit: monthly&#x60;). Nothing was asked; send it again after &#x60;Retry-After&#x60; seconds. |  -  |
| **502** | Google was asked and the page did not come. &#x60;search_metadata.verdict&#x60; says what stood in its place; &#x60;image_results&#x60; is empty. Not counted against the plan. |  -  |
| **503** | No capacity. With &#x60;Retry-After&#x60;: this process had no free slot, nothing was started or stored, and the same request, with the same &#x60;request_id&#x60;, can be sent again after that many seconds. Without it, &#x60;detail&#x60; says what is missing (no ready profile). |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="searchnews"></a>
# **SearchNews**
> NewsSearchResponse SearchNews (NewsSearchRequest newsSearchRequest)

Google News

Google News: the News tab of a search, as articles with their publisher and the time they were published.  One page of about ten articles a request, fetched with a plain request through one of the service's sessions. Counted on the light tier's limits, and against the plan as a search is: an answered request with articles counts, a failed one does not. A query Google has no news for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **newsSearchRequest** | [**NewsSearchRequest**](NewsSearchRequest.md) |  |  |

### Return type

[**NewsSearchResponse**](NewsSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/html


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The articles as JSON. For &#x60;format: \&quot;html\&quot;&#x60; Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers; for &#x60;\&quot;both\&quot;&#x60; the JSON with the page added as &#x60;html&#x60;. |  -  |
| **409** | The &#x60;request_id&#x60; cannot be answered from what is stored under it: its first request is still running, it was already used for a different request (another query, another endpoint), or the page was asked for (&#x60;format: \&quot;html\&quot;&#x60;) and the page of an answer is not stored. &#x60;detail&#x60; says which. |  -  |
| **402** | The account&#39;s paid credits are used (&#x60;limit: credits&#x60;). Nothing was asked; buying a plan in the dashboard brings them back. |  -  |
| **429** | The client is at one of its limits on the light tier, or its plan&#39;s searches this month are used (&#x60;limit: monthly&#x60;). Nothing was asked; send it again after &#x60;Retry-After&#x60; seconds. |  -  |
| **502** | Google was asked and the News page did not come. &#x60;search_metadata.verdict&#x60; says what stood in its place; &#x60;news_results&#x60; is empty. Not counted against the plan. |  -  |
| **503** | No capacity. With &#x60;Retry-After&#x60;: this process had no free slot, nothing was started or stored, and the same request, with the same &#x60;request_id&#x60;, can be sent again after that many seconds. Without it, &#x60;detail&#x60; says what is missing (no ready profile). |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="searchvideos"></a>
# **SearchVideos**
> VideosSearchResponse SearchVideos (VideosSearchRequest videosSearchRequest)

Google Videos

Google Videos: the Videos tab of a search, as videos with their platform, channel, age and length.  One page of about ten videos a request, fetched with a plain request through one of the service's sessions. Counted on the account's limits, and against the plan for 1 credit when it answers with videos; a failed one costs nothing. A query Google has no videos for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **videosSearchRequest** | [**VideosSearchRequest**](VideosSearchRequest.md) |  |  |

### Return type

[**VideosSearchResponse**](VideosSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/html


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The videos as JSON. For &#x60;format: \&quot;html\&quot;&#x60; Google&#39;s page itself as &#x60;text/html&#x60;, with the request&#39;s id and verdict in the &#x60;X-Search-Id&#x60; and &#x60;X-Verdict&#x60; headers; for &#x60;\&quot;both\&quot;&#x60; the JSON with the page added as &#x60;html&#x60;. |  -  |
| **409** | The &#x60;request_id&#x60; cannot be answered from what is stored under it: its first request is still running, it was already used for a different request (another query, another endpoint), or the page was asked for (&#x60;format: \&quot;html\&quot;&#x60;) and the page of an answer is not stored. &#x60;detail&#x60; says which. |  -  |
| **402** | The account&#39;s paid credits are used (&#x60;limit: credits&#x60;). Nothing was asked; buying a plan in the dashboard brings them back. |  -  |
| **429** | The client is at one of its account&#39;s limits, or its plan&#39;s credits this month are used (&#x60;limit: monthly&#x60;). Nothing was asked; send it again after &#x60;Retry-After&#x60; seconds. |  -  |
| **502** | Google was asked and the page did not come. &#x60;search_metadata.verdict&#x60; says what stood in its place; &#x60;video_results&#x60; is empty. Not counted against the plan. |  -  |
| **503** | No capacity. With &#x60;Retry-After&#x60;: this process had no free slot, nothing was started or stored, and the same request, with the same &#x60;request_id&#x60;, can be sent again after that many seconds. Without it, &#x60;detail&#x60; says what is missing (no ready profile). |  -  |
| **422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

