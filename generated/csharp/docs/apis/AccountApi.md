# ScrapeBeaver.Api.AccountApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**ExportUsage**](AccountApi.md#exportusage) | **GET** /v1/usage/export | Searches, one row each |
| [**GetLimits**](AccountApi.md#getlimits) | **GET** /v1/limits | Limits and what is in use |
| [**GetUsage**](AccountApi.md#getusage) | **GET** /v1/usage | Usage over a period |

<a id="exportusage"></a>
# **ExportUsage**
> ExportResponse ExportUsage (string format = null, string cursor = null, int limit = null, string order = null, string since = null, DateTime from = null, DateTime to = null)

Searches, one row each

The caller's searches over a period within the last 24 hours, one row each.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **format** | **string** | &#x60;csv&#x60; gives a file; the next cursor is in &#x60;X-Next-Cursor&#x60;. | [optional] [default to json] |
| **cursor** | **string** |  | [optional]  |
| **limit** | **int** | Searches per page. | [optional] [default to 200] |
| **order** | **string** | &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to asc] |
| **since** | **string** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional]  |
| **from** | **DateTime** | Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional]  |
| **to** | **DateTime** | End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional]  |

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

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="getlimits"></a>
# **GetLimits**
> ClientLimitsResponse GetLimits ()

Limits and what is in use

The caller's limits and, with limits enforced, what it has in use right now: the account's, which every request counts on, and the caps of the two endpoints that have one.  Not a search: it is not counted and changes nothing. While limits are not enforced the live numbers are null, as they are when the limit store does not answer.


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

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="getusage"></a>
# **GetUsage**
> UsageResponse GetUsage (string since = null, DateTime from = null, DateTime to = null)

Usage over a period

How much the caller's client used over a period within the last 24 hours, per tier and per key.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **since** | **string** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional]  |
| **from** | **DateTime** | Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional]  |
| **to** | **DateTime** | End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional]  |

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

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

