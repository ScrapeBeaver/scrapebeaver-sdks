# ScrapeBeaver.Api.LLMApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**CancelLlmTask**](LLMApi.md#cancelllmtask) | **POST** /v1/llm/tasks/{task_id}/cancel | Cancel a task that has not finished |
| [**CreateLlmTask**](LLMApi.md#createllmtask) | **POST** /v1/llm/{engine}/tasks | Ask one prompt to one engine |
| [**CreateLlmTasks**](LLMApi.md#createllmtasks) | **POST** /v1/llm/{engine}/tasks/bulk | Submit up to 500 prompts to one engine |
| [**ExportLlmUsage**](LLMApi.md#exportllmusage) | **GET** /v1/llm/usage/export | Tasks, one row each |
| [**GetLlmLimits**](LLMApi.md#getllmlimits) | **GET** /v1/llm/limits | LLM limits and what is in use |
| [**GetLlmTask**](LLMApi.md#getllmtask) | **GET** /v1/llm/tasks/{task_id} | One task, finished or not |
| [**GetLlmUsage**](LLMApi.md#getllmusage) | **GET** /v1/llm/usage | LLM usage over a period |
| [**ListLlmEngines**](LLMApi.md#listllmengines) | **GET** /v1/llm/engines | Engines available now, with price and typical time |
| [**ListLlmTasks**](LLMApi.md#listllmtasks) | **GET** /v1/llm/tasks | Tasks, newest first |

<a id="cancelllmtask"></a>
# **CancelLlmTask**
> LlmTask CancelLlmTask (string taskId)

Cancel a task that has not finished


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **taskId** | **string** |  |  |

### Return type

[**LlmTask**](LlmTask.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="createllmtask"></a>
# **CreateLlmTask**
> LlmTask CreateLlmTask (string engine, LlmTaskRequest llmTaskRequest, string idempotencyKey = null)

Ask one prompt to one engine


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **engine** | **string** |  |  |
| **llmTaskRequest** | [**LlmTaskRequest**](LlmTaskRequest.md) |  |  |
| **idempotencyKey** | **string** |  | [optional]  |

### Return type

[**LlmTask**](LlmTask.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **202** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |
| **200** | The task is already done. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="createllmtasks"></a>
# **CreateLlmTasks**
> LlmBulkResponse CreateLlmTasks (string engine, LlmBulkRequest llmBulkRequest)

Submit up to 500 prompts to one engine


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **engine** | **string** |  |  |
| **llmBulkRequest** | [**LlmBulkRequest**](LlmBulkRequest.md) |  |  |

### Return type

[**LlmBulkResponse**](LlmBulkResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **202** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="exportllmusage"></a>
# **ExportLlmUsage**
> LlmUsageExport ExportLlmUsage (string format = null, string cursor = null, int limit = null, string order = null, List<string> status = null, string since = null, DateTime from = null, DateTime to = null)

Tasks, one row each

The tasks created in the period, one row each, a page at a time.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **format** | **string** | &#x60;csv&#x60;: a file, the next cursor in &#x60;X-Next-Cursor&#x60;. | [optional] [default to json] |
| **cursor** | **string** |  | [optional]  |
| **limit** | **int** | Tasks per page. | [optional] [default to 200] |
| **order** | **string** | &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to asc] |
| **status** | [**List&lt;string&gt;**](string.md) | Only these statuses; &#x60;in_progress&#x60;: queued and running. | [optional]  |
| **since** | **string** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional]  |
| **from** | **DateTime** | Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional]  |
| **to** | **DateTime** | End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional]  |

### Return type

[**LlmUsageExport**](LlmUsageExport.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="getllmlimits"></a>
# **GetLlmLimits**
> LlmLimitsResponse GetLlmLimits ()

LLM limits and what is in use

The account's limits, and what it has in use now.


### Parameters
This endpoint does not need any parameter.
### Return type

[**LlmLimitsResponse**](LlmLimitsResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="getllmtask"></a>
# **GetLlmTask**
> LlmTask GetLlmTask (string taskId, int waitSeconds = null)

One task, finished or not


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **taskId** | **string** |  |  |
| **waitSeconds** | **int** |  | [optional] [default to 0] |

### Return type

[**LlmTask**](LlmTask.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="getllmusage"></a>
# **GetLlmUsage**
> LlmUsageResponse GetLlmUsage (string since = null, DateTime from = null, DateTime to = null)

LLM usage over a period

Tasks created in the period, in total, per engine and per key.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **since** | **string** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional]  |
| **from** | **DateTime** | Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional]  |
| **to** | **DateTime** | End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional]  |

### Return type

[**LlmUsageResponse**](LlmUsageResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="listllmengines"></a>
# **ListLlmEngines**
> LlmEngineList ListLlmEngines ()

Engines available now, with price and typical time


### Parameters
This endpoint does not need any parameter.
### Return type

[**LlmEngineList**](LlmEngineList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="listllmtasks"></a>
# **ListLlmTasks**
> LlmTaskPage ListLlmTasks (string engine = null, string status = null, string tag = null, DateTime since = null, string cursor = null, int limit = null)

Tasks, newest first


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **engine** | **string** |  | [optional]  |
| **status** | **string** |  | [optional]  |
| **tag** | **string** |  | [optional]  |
| **since** | **DateTime** |  | [optional]  |
| **cursor** | **string** |  | [optional]  |
| **limit** | **int** |  | [optional] [default to 100] |

### Return type

[**LlmTaskPage**](LlmTaskPage.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

