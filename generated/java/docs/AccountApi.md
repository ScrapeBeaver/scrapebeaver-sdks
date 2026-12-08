# AccountApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**exportUsage**](AccountApi.md#exportUsage) | **GET** /v1/usage/export | Searches, one row each |
| [**exportUsageWithHttpInfo**](AccountApi.md#exportUsageWithHttpInfo) | **GET** /v1/usage/export | Searches, one row each |
| [**getLimits**](AccountApi.md#getLimits) | **GET** /v1/limits | Limits and what is in use |
| [**getLimitsWithHttpInfo**](AccountApi.md#getLimitsWithHttpInfo) | **GET** /v1/limits | Limits and what is in use |
| [**getUsage**](AccountApi.md#getUsage) | **GET** /v1/usage | Usage over a period |
| [**getUsageWithHttpInfo**](AccountApi.md#getUsageWithHttpInfo) | **GET** /v1/usage | Usage over a period |



## exportUsage

> ExportResponse exportUsage(format, cursor, limit, order, since, from, to)

Searches, one row each

The caller&#39;s searches over a period within the last 24 hours, one row each.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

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

        AccountApi apiInstance = new AccountApi(defaultClient);
        String format = "json"; // String | `csv` gives a file; the next cursor is in `X-Next-Cursor`.
        String cursor = "cursor_example"; // String | 
        Integer limit = 200; // Integer | Searches per page.
        String order = "asc"; // String | `asc`: oldest first. `desc`: newest first.
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; now when left out.
        try {
            ExportResponse result = apiInstance.exportUsage(format, cursor, limit, order, since, from, to);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#exportUsage");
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
| **format** | **String**| &#x60;csv&#x60; gives a file; the next cursor is in &#x60;X-Next-Cursor&#x60;. | [optional] [default to json] [enum: json, csv] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**| Searches per page. | [optional] [default to 200] |
| **order** | **String**| &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to asc] [enum: asc, desc] |
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**ExportResponse**](ExportResponse.md)


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

## exportUsageWithHttpInfo

> ApiResponse<ExportResponse> exportUsage exportUsageWithHttpInfo(format, cursor, limit, order, since, from, to)

Searches, one row each

The caller&#39;s searches over a period within the last 24 hours, one row each.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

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

        AccountApi apiInstance = new AccountApi(defaultClient);
        String format = "json"; // String | `csv` gives a file; the next cursor is in `X-Next-Cursor`.
        String cursor = "cursor_example"; // String | 
        Integer limit = 200; // Integer | Searches per page.
        String order = "asc"; // String | `asc`: oldest first. `desc`: newest first.
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; now when left out.
        try {
            ApiResponse<ExportResponse> response = apiInstance.exportUsageWithHttpInfo(format, cursor, limit, order, since, from, to);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#exportUsage");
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
| **format** | **String**| &#x60;csv&#x60; gives a file; the next cursor is in &#x60;X-Next-Cursor&#x60;. | [optional] [default to json] [enum: json, csv] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**| Searches per page. | [optional] [default to 200] |
| **order** | **String**| &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to asc] [enum: asc, desc] |
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

ApiResponse<[**ExportResponse**](ExportResponse.md)>


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |


## getLimits

> ClientLimitsResponse getLimits()

Limits and what is in use

The caller&#39;s limits and, with limits enforced, what it has in use right now: the account&#39;s, which every request counts on, and the caps of the two endpoints that have one.  Not a search: it is not counted and changes nothing. While limits are not enforced the live numbers are null, as they are when the limit store does not answer.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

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

        AccountApi apiInstance = new AccountApi(defaultClient);
        try {
            ClientLimitsResponse result = apiInstance.getLimits();
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getLimits");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**ClientLimitsResponse**](ClientLimitsResponse.md)


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |

## getLimitsWithHttpInfo

> ApiResponse<ClientLimitsResponse> getLimits getLimitsWithHttpInfo()

Limits and what is in use

The caller&#39;s limits and, with limits enforced, what it has in use right now: the account&#39;s, which every request counts on, and the caps of the two endpoints that have one.  Not a search: it is not counted and changes nothing. While limits are not enforced the live numbers are null, as they are when the limit store does not answer.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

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

        AccountApi apiInstance = new AccountApi(defaultClient);
        try {
            ApiResponse<ClientLimitsResponse> response = apiInstance.getLimitsWithHttpInfo();
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getLimits");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

ApiResponse<[**ClientLimitsResponse**](ClientLimitsResponse.md)>


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |


## getUsage

> UsageResponse getUsage(since, from, to)

Usage over a period

How much the caller&#39;s client used over a period within the last 24 hours, per tier and per key.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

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

        AccountApi apiInstance = new AccountApi(defaultClient);
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; now when left out.
        try {
            UsageResponse result = apiInstance.getUsage(since, from, to);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getUsage");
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
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**UsageResponse**](UsageResponse.md)


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

## getUsageWithHttpInfo

> ApiResponse<UsageResponse> getUsage getUsageWithHttpInfo(since, from, to)

Usage over a period

How much the caller&#39;s client used over a period within the last 24 hours, per tier and per key.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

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

        AccountApi apiInstance = new AccountApi(defaultClient);
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; now when left out.
        try {
            ApiResponse<UsageResponse> response = apiInstance.getUsageWithHttpInfo(since, from, to);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getUsage");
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
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

ApiResponse<[**UsageResponse**](UsageResponse.md)>


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

