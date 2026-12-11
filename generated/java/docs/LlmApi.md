# LlmApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**cancelLlmTask**](LlmApi.md#cancelLlmTask) | **POST** /v1/llm/tasks/{task_id}/cancel | Cancel a task that has not finished |
| [**cancelLlmTaskWithHttpInfo**](LlmApi.md#cancelLlmTaskWithHttpInfo) | **POST** /v1/llm/tasks/{task_id}/cancel | Cancel a task that has not finished |
| [**createLlmTask**](LlmApi.md#createLlmTask) | **POST** /v1/llm/{engine}/tasks | Ask one prompt to one engine |
| [**createLlmTaskWithHttpInfo**](LlmApi.md#createLlmTaskWithHttpInfo) | **POST** /v1/llm/{engine}/tasks | Ask one prompt to one engine |
| [**createLlmTasks**](LlmApi.md#createLlmTasks) | **POST** /v1/llm/{engine}/tasks/bulk | Submit up to 500 prompts to one engine |
| [**createLlmTasksWithHttpInfo**](LlmApi.md#createLlmTasksWithHttpInfo) | **POST** /v1/llm/{engine}/tasks/bulk | Submit up to 500 prompts to one engine |
| [**exportLlmUsage**](LlmApi.md#exportLlmUsage) | **GET** /v1/llm/usage/export | Tasks, one row each |
| [**exportLlmUsageWithHttpInfo**](LlmApi.md#exportLlmUsageWithHttpInfo) | **GET** /v1/llm/usage/export | Tasks, one row each |
| [**getLlmLimits**](LlmApi.md#getLlmLimits) | **GET** /v1/llm/limits | LLM limits and what is in use |
| [**getLlmLimitsWithHttpInfo**](LlmApi.md#getLlmLimitsWithHttpInfo) | **GET** /v1/llm/limits | LLM limits and what is in use |
| [**getLlmTask**](LlmApi.md#getLlmTask) | **GET** /v1/llm/tasks/{task_id} | One task, finished or not |
| [**getLlmTaskWithHttpInfo**](LlmApi.md#getLlmTaskWithHttpInfo) | **GET** /v1/llm/tasks/{task_id} | One task, finished or not |
| [**getLlmUsage**](LlmApi.md#getLlmUsage) | **GET** /v1/llm/usage | LLM usage over a period |
| [**getLlmUsageWithHttpInfo**](LlmApi.md#getLlmUsageWithHttpInfo) | **GET** /v1/llm/usage | LLM usage over a period |
| [**listLlmEngines**](LlmApi.md#listLlmEngines) | **GET** /v1/llm/engines | Engines available now, with price and typical time |
| [**listLlmEnginesWithHttpInfo**](LlmApi.md#listLlmEnginesWithHttpInfo) | **GET** /v1/llm/engines | Engines available now, with price and typical time |
| [**listLlmTasks**](LlmApi.md#listLlmTasks) | **GET** /v1/llm/tasks | Tasks, newest first |
| [**listLlmTasksWithHttpInfo**](LlmApi.md#listLlmTasksWithHttpInfo) | **GET** /v1/llm/tasks | Tasks, newest first |



## cancelLlmTask

> LlmTask cancelLlmTask(taskId)

Cancel a task that has not finished

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String taskId = "taskId_example"; // String | 
        try {
            LlmTask result = apiInstance.cancelLlmTask(taskId);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#cancelLlmTask");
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
| **taskId** | **String**|  | |

### Return type

[**LlmTask**](LlmTask.md)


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

## cancelLlmTaskWithHttpInfo

> ApiResponse<LlmTask> cancelLlmTask cancelLlmTaskWithHttpInfo(taskId)

Cancel a task that has not finished

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String taskId = "taskId_example"; // String | 
        try {
            ApiResponse<LlmTask> response = apiInstance.cancelLlmTaskWithHttpInfo(taskId);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#cancelLlmTask");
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
| **taskId** | **String**|  | |

### Return type

ApiResponse<[**LlmTask**](LlmTask.md)>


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


## createLlmTask

> LlmTask createLlmTask(engine, llmTaskRequest, idempotencyKey)

Ask one prompt to one engine

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String engine = "engine_example"; // String | 
        LlmTaskRequest llmTaskRequest = new LlmTaskRequest(); // LlmTaskRequest | 
        String idempotencyKey = "idempotencyKey_example"; // String | 
        try {
            LlmTask result = apiInstance.createLlmTask(engine, llmTaskRequest, idempotencyKey);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#createLlmTask");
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
| **engine** | **String**|  | |
| **llmTaskRequest** | [**LlmTaskRequest**](LlmTaskRequest.md)|  | |
| **idempotencyKey** | **String**|  | [optional] |

### Return type

[**LlmTask**](LlmTask.md)


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **202** | Successful Response |  -  |
| **422** | Validation Error |  -  |

## createLlmTaskWithHttpInfo

> ApiResponse<LlmTask> createLlmTask createLlmTaskWithHttpInfo(engine, llmTaskRequest, idempotencyKey)

Ask one prompt to one engine

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String engine = "engine_example"; // String | 
        LlmTaskRequest llmTaskRequest = new LlmTaskRequest(); // LlmTaskRequest | 
        String idempotencyKey = "idempotencyKey_example"; // String | 
        try {
            ApiResponse<LlmTask> response = apiInstance.createLlmTaskWithHttpInfo(engine, llmTaskRequest, idempotencyKey);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#createLlmTask");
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
| **engine** | **String**|  | |
| **llmTaskRequest** | [**LlmTaskRequest**](LlmTaskRequest.md)|  | |
| **idempotencyKey** | **String**|  | [optional] |

### Return type

ApiResponse<[**LlmTask**](LlmTask.md)>


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **202** | Successful Response |  -  |
| **422** | Validation Error |  -  |


## createLlmTasks

> LlmBulkResponse createLlmTasks(engine, llmBulkRequest)

Submit up to 500 prompts to one engine

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String engine = "engine_example"; // String | 
        LlmBulkRequest llmBulkRequest = new LlmBulkRequest(); // LlmBulkRequest | 
        try {
            LlmBulkResponse result = apiInstance.createLlmTasks(engine, llmBulkRequest);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#createLlmTasks");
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
| **engine** | **String**|  | |
| **llmBulkRequest** | [**LlmBulkRequest**](LlmBulkRequest.md)|  | |

### Return type

[**LlmBulkResponse**](LlmBulkResponse.md)


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **202** | Successful Response |  -  |
| **422** | Validation Error |  -  |

## createLlmTasksWithHttpInfo

> ApiResponse<LlmBulkResponse> createLlmTasks createLlmTasksWithHttpInfo(engine, llmBulkRequest)

Submit up to 500 prompts to one engine

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String engine = "engine_example"; // String | 
        LlmBulkRequest llmBulkRequest = new LlmBulkRequest(); // LlmBulkRequest | 
        try {
            ApiResponse<LlmBulkResponse> response = apiInstance.createLlmTasksWithHttpInfo(engine, llmBulkRequest);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#createLlmTasks");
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
| **engine** | **String**|  | |
| **llmBulkRequest** | [**LlmBulkRequest**](LlmBulkRequest.md)|  | |

### Return type

ApiResponse<[**LlmBulkResponse**](LlmBulkResponse.md)>


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **202** | Successful Response |  -  |
| **422** | Validation Error |  -  |


## exportLlmUsage

> LlmUsageExport exportLlmUsage(format, cursor, limit, order, status, since, from, to)

Tasks, one row each

The tasks created in the period, one row each, a page at a time.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String format = "json"; // String | `csv`: a file, the next cursor in `X-Next-Cursor`.
        String cursor = "cursor_example"; // String | 
        Integer limit = 200; // Integer | Tasks per page.
        String order = "asc"; // String | `asc`: oldest first. `desc`: newest first.
        List<String> status = Arrays.asList(); // List<String> | Only these statuses; `in_progress`: queued and running.
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; default now.
        try {
            LlmUsageExport result = apiInstance.exportLlmUsage(format, cursor, limit, order, status, since, from, to);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#exportLlmUsage");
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
| **format** | **String**| &#x60;csv&#x60;: a file, the next cursor in &#x60;X-Next-Cursor&#x60;. | [optional] [default to json] [enum: json, csv] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**| Tasks per page. | [optional] [default to 200] |
| **order** | **String**| &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to asc] [enum: asc, desc] |
| **status** | [**List&lt;String&gt;**](String.md)| Only these statuses; &#x60;in_progress&#x60;: queued and running. | [optional] |
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

[**LlmUsageExport**](LlmUsageExport.md)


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

## exportLlmUsageWithHttpInfo

> ApiResponse<LlmUsageExport> exportLlmUsage exportLlmUsageWithHttpInfo(format, cursor, limit, order, status, since, from, to)

Tasks, one row each

The tasks created in the period, one row each, a page at a time.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String format = "json"; // String | `csv`: a file, the next cursor in `X-Next-Cursor`.
        String cursor = "cursor_example"; // String | 
        Integer limit = 200; // Integer | Tasks per page.
        String order = "asc"; // String | `asc`: oldest first. `desc`: newest first.
        List<String> status = Arrays.asList(); // List<String> | Only these statuses; `in_progress`: queued and running.
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; default now.
        try {
            ApiResponse<LlmUsageExport> response = apiInstance.exportLlmUsageWithHttpInfo(format, cursor, limit, order, status, since, from, to);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#exportLlmUsage");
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
| **format** | **String**| &#x60;csv&#x60;: a file, the next cursor in &#x60;X-Next-Cursor&#x60;. | [optional] [default to json] [enum: json, csv] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**| Tasks per page. | [optional] [default to 200] |
| **order** | **String**| &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to asc] [enum: asc, desc] |
| **status** | [**List&lt;String&gt;**](String.md)| Only these statuses; &#x60;in_progress&#x60;: queued and running. | [optional] |
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

ApiResponse<[**LlmUsageExport**](LlmUsageExport.md)>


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


## getLlmLimits

> LlmLimitsResponse getLlmLimits()

LLM limits and what is in use

The account&#39;s limits, and what it has in use now.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        try {
            LlmLimitsResponse result = apiInstance.getLlmLimits();
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#getLlmLimits");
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

[**LlmLimitsResponse**](LlmLimitsResponse.md)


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

## getLlmLimitsWithHttpInfo

> ApiResponse<LlmLimitsResponse> getLlmLimits getLlmLimitsWithHttpInfo()

LLM limits and what is in use

The account&#39;s limits, and what it has in use now.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        try {
            ApiResponse<LlmLimitsResponse> response = apiInstance.getLlmLimitsWithHttpInfo();
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#getLlmLimits");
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

ApiResponse<[**LlmLimitsResponse**](LlmLimitsResponse.md)>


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


## getLlmTask

> LlmTask getLlmTask(taskId, waitSeconds)

One task, finished or not

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String taskId = "taskId_example"; // String | 
        Integer waitSeconds = 0; // Integer | 
        try {
            LlmTask result = apiInstance.getLlmTask(taskId, waitSeconds);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#getLlmTask");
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
| **taskId** | **String**|  | |
| **waitSeconds** | **Integer**|  | [optional] [default to 0] |

### Return type

[**LlmTask**](LlmTask.md)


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

## getLlmTaskWithHttpInfo

> ApiResponse<LlmTask> getLlmTask getLlmTaskWithHttpInfo(taskId, waitSeconds)

One task, finished or not

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String taskId = "taskId_example"; // String | 
        Integer waitSeconds = 0; // Integer | 
        try {
            ApiResponse<LlmTask> response = apiInstance.getLlmTaskWithHttpInfo(taskId, waitSeconds);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#getLlmTask");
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
| **taskId** | **String**|  | |
| **waitSeconds** | **Integer**|  | [optional] [default to 0] |

### Return type

ApiResponse<[**LlmTask**](LlmTask.md)>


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


## getLlmUsage

> LlmUsageResponse getLlmUsage(since, from, to)

LLM usage over a period

Tasks created in the period, in total, per engine and per key.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; default now.
        try {
            LlmUsageResponse result = apiInstance.getLlmUsage(since, from, to);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#getLlmUsage");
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
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

[**LlmUsageResponse**](LlmUsageResponse.md)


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

## getLlmUsageWithHttpInfo

> ApiResponse<LlmUsageResponse> getLlmUsage getLlmUsageWithHttpInfo(since, from, to)

LLM usage over a period

Tasks created in the period, in total, per engine and per key.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String since = "since_example"; // String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
        OffsetDateTime from = OffsetDateTime.now(); // OffsetDateTime | Start of the period, UTC. Instead of `since`.
        OffsetDateTime to = OffsetDateTime.now(); // OffsetDateTime | End of the period, UTC, not included. Needs `from`; default now.
        try {
            ApiResponse<LlmUsageResponse> response = apiInstance.getLlmUsageWithHttpInfo(since, from, to);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#getLlmUsage");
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
| **since** | **String**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **OffsetDateTime**| Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **OffsetDateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

ApiResponse<[**LlmUsageResponse**](LlmUsageResponse.md)>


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


## listLlmEngines

> LlmEngineList listLlmEngines()

Engines available now, with price and typical time

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        try {
            LlmEngineList result = apiInstance.listLlmEngines();
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#listLlmEngines");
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

[**LlmEngineList**](LlmEngineList.md)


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

## listLlmEnginesWithHttpInfo

> ApiResponse<LlmEngineList> listLlmEngines listLlmEnginesWithHttpInfo()

Engines available now, with price and typical time

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        try {
            ApiResponse<LlmEngineList> response = apiInstance.listLlmEnginesWithHttpInfo();
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#listLlmEngines");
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

ApiResponse<[**LlmEngineList**](LlmEngineList.md)>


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


## listLlmTasks

> LlmTaskPage listLlmTasks(engine, status, tag, since, cursor, limit)

Tasks, newest first

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String engine = "engine_example"; // String | 
        String status = "status_example"; // String | 
        String tag = "tag_example"; // String | 
        OffsetDateTime since = OffsetDateTime.now(); // OffsetDateTime | 
        String cursor = "cursor_example"; // String | 
        Integer limit = 100; // Integer | 
        try {
            LlmTaskPage result = apiInstance.listLlmTasks(engine, status, tag, since, cursor, limit);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#listLlmTasks");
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
| **engine** | **String**|  | [optional] |
| **status** | **String**|  | [optional] |
| **tag** | **String**|  | [optional] |
| **since** | **OffsetDateTime**|  | [optional] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**|  | [optional] [default to 100] |

### Return type

[**LlmTaskPage**](LlmTaskPage.md)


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

## listLlmTasksWithHttpInfo

> ApiResponse<LlmTaskPage> listLlmTasks listLlmTasksWithHttpInfo(engine, status, tag, since, cursor, limit)

Tasks, newest first

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.LlmApi;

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

        LlmApi apiInstance = new LlmApi(defaultClient);
        String engine = "engine_example"; // String | 
        String status = "status_example"; // String | 
        String tag = "tag_example"; // String | 
        OffsetDateTime since = OffsetDateTime.now(); // OffsetDateTime | 
        String cursor = "cursor_example"; // String | 
        Integer limit = 100; // Integer | 
        try {
            ApiResponse<LlmTaskPage> response = apiInstance.listLlmTasksWithHttpInfo(engine, status, tag, since, cursor, limit);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling LlmApi#listLlmTasks");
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
| **engine** | **String**|  | [optional] |
| **status** | **String**|  | [optional] |
| **tag** | **String**|  | [optional] |
| **since** | **OffsetDateTime**|  | [optional] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**|  | [optional] [default to 100] |

### Return type

ApiResponse<[**LlmTaskPage**](LlmTaskPage.md)>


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

