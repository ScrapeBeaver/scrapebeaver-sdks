# SearchApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**resolveLinks**](SearchApi.md#resolveLinks) | **POST** /v1/resolve | Resolve pending links |
| [**resolveLinksWithHttpInfo**](SearchApi.md#resolveLinksWithHttpInfo) | **POST** /v1/resolve | Resolve pending links |
| [**search**](SearchApi.md#search) | **POST** /v1/search/light | Google Search |
| [**searchWithHttpInfo**](SearchApi.md#searchWithHttpInfo) | **POST** /v1/search/light | Google Search |
| [**searchAiOverview**](SearchApi.md#searchAiOverview) | **POST** /v1/search/ai-overview | Google AI Overview |
| [**searchAiOverviewWithHttpInfo**](SearchApi.md#searchAiOverviewWithHttpInfo) | **POST** /v1/search/ai-overview | Google AI Overview |
| [**searchImages**](SearchApi.md#searchImages) | **POST** /v1/search/images | Google Images |
| [**searchImagesWithHttpInfo**](SearchApi.md#searchImagesWithHttpInfo) | **POST** /v1/search/images | Google Images |
| [**searchNews**](SearchApi.md#searchNews) | **POST** /v1/search/news | Google News |
| [**searchNewsWithHttpInfo**](SearchApi.md#searchNewsWithHttpInfo) | **POST** /v1/search/news | Google News |
| [**searchVideos**](SearchApi.md#searchVideos) | **POST** /v1/search/videos | Google Videos |
| [**searchVideosWithHttpInfo**](SearchApi.md#searchVideosWithHttpInfo) | **POST** /v1/search/videos | Google Videos |



## resolveLinks

> ResolveResponse resolveLinks(resolveRequest)

Resolve pending links

The addresses behind a search&#39;s &#x60;/goto&#x60; links.  Google lets a results page&#39;s &#x60;/goto&#x60; links through about 150 s after the search (the search&#39;s &#x60;search_metadata.resolve_after&#x60;). Called before, the answer is &#x60;pending&#x60; with &#x60;retry_after&#x60;, and nothing is asked; with &#x60;wait: true&#x60; the call is held open until then. Called after, each link is asked once, and the answer is &#x60;complete&#x60;, or &#x60;partial&#x60; when some ran out of time. An address found is kept with the search: a later call, and a repeat of the search&#39;s &#x60;request_id&#x60;, return it without asking Google again. Only links the search returned can be asked. Free: not counted as a search.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        ResolveRequest resolveRequest = new ResolveRequest(); // ResolveRequest | 
        try {
            ResolveResponse result = apiInstance.resolveLinks(resolveRequest);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#resolveLinks");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **resolveRequest** | [**ResolveRequest**](ResolveRequest.md)|  | |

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

## resolveLinksWithHttpInfo

> ApiResponse<ResolveResponse> resolveLinks resolveLinksWithHttpInfo(resolveRequest)

Resolve pending links

The addresses behind a search&#39;s &#x60;/goto&#x60; links.  Google lets a results page&#39;s &#x60;/goto&#x60; links through about 150 s after the search (the search&#39;s &#x60;search_metadata.resolve_after&#x60;). Called before, the answer is &#x60;pending&#x60; with &#x60;retry_after&#x60;, and nothing is asked; with &#x60;wait: true&#x60; the call is held open until then. Called after, each link is asked once, and the answer is &#x60;complete&#x60;, or &#x60;partial&#x60; when some ran out of time. An address found is kept with the search: a later call, and a repeat of the search&#39;s &#x60;request_id&#x60;, return it without asking Google again. Only links the search returned can be asked. Free: not counted as a search.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        ResolveRequest resolveRequest = new ResolveRequest(); // ResolveRequest | 
        try {
            ApiResponse<ResolveResponse> response = apiInstance.resolveLinksWithHttpInfo(resolveRequest);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#resolveLinks");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **resolveRequest** | [**ResolveRequest**](ResolveRequest.md)|  | |

### Return type

ApiResponse<[**ResolveResponse**](ResolveResponse.md)>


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


## search

> LightSearchResponse search(lightSearchRequest)

Google Search

Google&#39;s results page for a query: organic results and Google&#39;s main blocks, as JSON, HTML or both. With &#x60;pages&#x60;, several pages of the search in one call.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        LightSearchRequest lightSearchRequest = new LightSearchRequest(); // LightSearchRequest | 
        try {
            LightSearchResponse result = apiInstance.search(lightSearchRequest);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#search");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **lightSearchRequest** | [**LightSearchRequest**](LightSearchRequest.md)|  | |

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

## searchWithHttpInfo

> ApiResponse<LightSearchResponse> search searchWithHttpInfo(lightSearchRequest)

Google Search

Google&#39;s results page for a query: organic results and Google&#39;s main blocks, as JSON, HTML or both. With &#x60;pages&#x60;, several pages of the search in one call.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        LightSearchRequest lightSearchRequest = new LightSearchRequest(); // LightSearchRequest | 
        try {
            ApiResponse<LightSearchResponse> response = apiInstance.searchWithHttpInfo(lightSearchRequest);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#search");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **lightSearchRequest** | [**LightSearchRequest**](LightSearchRequest.md)|  | |

### Return type

ApiResponse<[**LightSearchResponse**](LightSearchResponse.md)>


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


## searchAiOverview

> AiOverviewSearchResponse searchAiOverview(aiOverviewRequest)

Google AI Overview

The AI Overview of a search: the text Google writes above its results, with the pages it cites.  A light search asked for its overview, answered with that alone: where the overview is in the results page it is read from it, and where Google loads it after the page it is asked for too, which can add a few seconds. Google writes one for some queries only, so &#x60;ai_overview&#x60; is absent where it gave none; the request is counted as a search is either way (1 credit when the results page came), since the page was asked and read.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        AiOverviewRequest aiOverviewRequest = new AiOverviewRequest(); // AiOverviewRequest | 
        try {
            AiOverviewSearchResponse result = apiInstance.searchAiOverview(aiOverviewRequest);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchAiOverview");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **aiOverviewRequest** | [**AiOverviewRequest**](AiOverviewRequest.md)|  | |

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

## searchAiOverviewWithHttpInfo

> ApiResponse<AiOverviewSearchResponse> searchAiOverview searchAiOverviewWithHttpInfo(aiOverviewRequest)

Google AI Overview

The AI Overview of a search: the text Google writes above its results, with the pages it cites.  A light search asked for its overview, answered with that alone: where the overview is in the results page it is read from it, and where Google loads it after the page it is asked for too, which can add a few seconds. Google writes one for some queries only, so &#x60;ai_overview&#x60; is absent where it gave none; the request is counted as a search is either way (1 credit when the results page came), since the page was asked and read.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        AiOverviewRequest aiOverviewRequest = new AiOverviewRequest(); // AiOverviewRequest | 
        try {
            ApiResponse<AiOverviewSearchResponse> response = apiInstance.searchAiOverviewWithHttpInfo(aiOverviewRequest);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchAiOverview");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **aiOverviewRequest** | [**AiOverviewRequest**](AiOverviewRequest.md)|  | |

### Return type

ApiResponse<[**AiOverviewSearchResponse**](AiOverviewSearchResponse.md)>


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


## searchImages

> ImagesSearchResponse searchImages(imagesSearchRequest)

Google Images

Google Images: the Images tab of a search, each image with its own address, its size, Google&#39;s small copy and the page it is on.  The tab&#39;s first page, about a hundred images, fetched with a plain request through one of the service&#39;s sessions. Counted on the account&#39;s limits, and against the plan for 2 credits when it answers with images (the page is several times a search&#39;s in size); a failed one costs nothing. A query Google has no images for is a failed one (502, &#x60;empty&#x60;). A repeated &#x60;request_id&#x60; is answered from storage.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        ImagesSearchRequest imagesSearchRequest = new ImagesSearchRequest(); // ImagesSearchRequest | 
        try {
            ImagesSearchResponse result = apiInstance.searchImages(imagesSearchRequest);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchImages");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **imagesSearchRequest** | [**ImagesSearchRequest**](ImagesSearchRequest.md)|  | |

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

## searchImagesWithHttpInfo

> ApiResponse<ImagesSearchResponse> searchImages searchImagesWithHttpInfo(imagesSearchRequest)

Google Images

Google Images: the Images tab of a search, each image with its own address, its size, Google&#39;s small copy and the page it is on.  The tab&#39;s first page, about a hundred images, fetched with a plain request through one of the service&#39;s sessions. Counted on the account&#39;s limits, and against the plan for 2 credits when it answers with images (the page is several times a search&#39;s in size); a failed one costs nothing. A query Google has no images for is a failed one (502, &#x60;empty&#x60;). A repeated &#x60;request_id&#x60; is answered from storage.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        ImagesSearchRequest imagesSearchRequest = new ImagesSearchRequest(); // ImagesSearchRequest | 
        try {
            ApiResponse<ImagesSearchResponse> response = apiInstance.searchImagesWithHttpInfo(imagesSearchRequest);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchImages");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **imagesSearchRequest** | [**ImagesSearchRequest**](ImagesSearchRequest.md)|  | |

### Return type

ApiResponse<[**ImagesSearchResponse**](ImagesSearchResponse.md)>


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


## searchNews

> NewsSearchResponse searchNews(newsSearchRequest)

Google News

Google News: the News tab of a search, as articles with their publisher and the time they were published.  One page of about ten articles a request, fetched with a plain request through one of the service&#39;s sessions. Counted on the light tier&#39;s limits, and against the plan as a search is: an answered request with articles counts, a failed one does not. A query Google has no news for is a failed one (502, &#x60;empty&#x60;). A repeated &#x60;request_id&#x60; is answered from storage.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        NewsSearchRequest newsSearchRequest = new NewsSearchRequest(); // NewsSearchRequest | 
        try {
            NewsSearchResponse result = apiInstance.searchNews(newsSearchRequest);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchNews");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **newsSearchRequest** | [**NewsSearchRequest**](NewsSearchRequest.md)|  | |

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

## searchNewsWithHttpInfo

> ApiResponse<NewsSearchResponse> searchNews searchNewsWithHttpInfo(newsSearchRequest)

Google News

Google News: the News tab of a search, as articles with their publisher and the time they were published.  One page of about ten articles a request, fetched with a plain request through one of the service&#39;s sessions. Counted on the light tier&#39;s limits, and against the plan as a search is: an answered request with articles counts, a failed one does not. A query Google has no news for is a failed one (502, &#x60;empty&#x60;). A repeated &#x60;request_id&#x60; is answered from storage.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        NewsSearchRequest newsSearchRequest = new NewsSearchRequest(); // NewsSearchRequest | 
        try {
            ApiResponse<NewsSearchResponse> response = apiInstance.searchNewsWithHttpInfo(newsSearchRequest);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchNews");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **newsSearchRequest** | [**NewsSearchRequest**](NewsSearchRequest.md)|  | |

### Return type

ApiResponse<[**NewsSearchResponse**](NewsSearchResponse.md)>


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


## searchVideos

> VideosSearchResponse searchVideos(videosSearchRequest)

Google Videos

Google Videos: the Videos tab of a search, as videos with their platform, channel, age and length.  One page of about ten videos a request, fetched with a plain request through one of the service&#39;s sessions. Counted on the account&#39;s limits, and against the plan for 1 credit when it answers with videos; a failed one costs nothing. A query Google has no videos for is a failed one (502, &#x60;empty&#x60;). A repeated &#x60;request_id&#x60; is answered from storage.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        VideosSearchRequest videosSearchRequest = new VideosSearchRequest(); // VideosSearchRequest | 
        try {
            VideosSearchResponse result = apiInstance.searchVideos(videosSearchRequest);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchVideos");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **videosSearchRequest** | [**VideosSearchRequest**](VideosSearchRequest.md)|  | |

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

## searchVideosWithHttpInfo

> ApiResponse<VideosSearchResponse> searchVideos searchVideosWithHttpInfo(videosSearchRequest)

Google Videos

Google Videos: the Videos tab of a search, as videos with their platform, channel, age and length.  One page of about ten videos a request, fetched with a plain request through one of the service&#39;s sessions. Counted on the account&#39;s limits, and against the plan for 1 credit when it answers with videos; a failed one costs nothing. A query Google has no videos for is a failed one (502, &#x60;empty&#x60;). A repeated &#x60;request_id&#x60; is answered from storage.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.SearchApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        SearchApi apiInstance = new SearchApi(defaultClient);
        VideosSearchRequest videosSearchRequest = new VideosSearchRequest(); // VideosSearchRequest | 
        try {
            ApiResponse<VideosSearchResponse> response = apiInstance.searchVideosWithHttpInfo(videosSearchRequest);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling SearchApi#searchVideos");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **videosSearchRequest** | [**VideosSearchRequest**](VideosSearchRequest.md)|  | |

### Return type

ApiResponse<[**VideosSearchResponse**](VideosSearchResponse.md)>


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

