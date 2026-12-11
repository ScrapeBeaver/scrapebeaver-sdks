# ScrapeBeaver.Api.AccountApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**GetBalance**](AccountApi.md#getbalance) | **GET** /v1/account/balance | Credits available |
| [**GetLedger**](AccountApi.md#getledger) | **GET** /v1/account/ledger | Credit history |

<a id="getbalance"></a>
# **GetBalance**
> BalanceResponse GetBalance ()

Credits available

Paid credits left, credits held for running work, the month's allowance and use, what fits now.


### Parameters
This endpoint does not need any parameter.
### Return type

[**BalanceResponse**](BalanceResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **401** | Missing, unknown or revoked API key, or a suspended account. |  -  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="getledger"></a>
# **GetLedger**
> LedgerResponse GetLedger (string product = null, DateTime since = null, string cursor = null, int limit = null)

Credit history

The account's credit history, newest first: paid periods, refunds, operators' grants, charges.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **product** | **string** |  | [optional]  |
| **since** | **DateTime** |  | [optional]  |
| **cursor** | **string** |  | [optional]  |
| **limit** | **int** |  | [optional] [default to 100] |

### Return type

[**LedgerResponse**](LedgerResponse.md)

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

