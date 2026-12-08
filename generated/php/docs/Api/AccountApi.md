# ScrapeBeaver\AccountApi



All URIs are relative to https://api.scrapebeaver.com, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**exportUsage()**](AccountApi.md#exportUsage) | **GET** /v1/usage/export | Searches, one row each |
| [**getLimits()**](AccountApi.md#getLimits) | **GET** /v1/limits | Limits and what is in use |
| [**getUsage()**](AccountApi.md#getUsage) | **GET** /v1/usage | Usage over a period |


## `exportUsage()`

```php
exportUsage($format, $cursor, $limit, $order, $since, $from, $to): \ScrapeBeaver\Model\ExportResponse
```

Searches, one row each

The caller's searches over a period within the last 24 hours, one row each.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure API key authorization: ApiKey
$config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setApiKey('X-API-Key', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setApiKeyPrefix('X-API-Key', 'Bearer');

// Configure Bearer authorization: BearerKey
$config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new ScrapeBeaver\Api\AccountApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$format = 'json'; // string | `csv` gives a file; the next cursor is in `X-Next-Cursor`.
$cursor = 'cursor_example'; // string
$limit = 200; // int | Searches per page.
$order = 'asc'; // string | `asc`: oldest first. `desc`: newest first.
$since = 'since_example'; // string | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
$from = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
$to = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | End of the period, UTC, not included. Needs `from`; now when left out.

try {
    $result = $apiInstance->exportUsage($format, $cursor, $limit, $order, $since, $from, $to);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling AccountApi->exportUsage: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **format** | **string**| &#x60;csv&#x60; gives a file; the next cursor is in &#x60;X-Next-Cursor&#x60;. | [optional] [default to &#39;json&#39;] |
| **cursor** | **string**|  | [optional] |
| **limit** | **int**| Searches per page. | [optional] [default to 200] |
| **order** | **string**| &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to &#39;asc&#39;] |
| **since** | **string**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **\DateTime**| Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **\DateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**\ScrapeBeaver\Model\ExportResponse**](../Model/ExportResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getLimits()`

```php
getLimits(): \ScrapeBeaver\Model\ClientLimitsResponse
```

Limits and what is in use

The caller's limits and, with limits enforced, what it has in use right now: the account's, which every request counts on, and the caps of the two endpoints that have one.  Not a search: it is not counted and changes nothing. While limits are not enforced the live numbers are null, as they are when the limit store does not answer.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure API key authorization: ApiKey
$config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setApiKey('X-API-Key', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setApiKeyPrefix('X-API-Key', 'Bearer');

// Configure Bearer authorization: BearerKey
$config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new ScrapeBeaver\Api\AccountApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $result = $apiInstance->getLimits();
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling AccountApi->getLimits: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**\ScrapeBeaver\Model\ClientLimitsResponse**](../Model/ClientLimitsResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getUsage()`

```php
getUsage($since, $from, $to): \ScrapeBeaver\Model\UsageResponse
```

Usage over a period

How much the caller's client used over a period within the last 24 hours, per tier and per key.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure API key authorization: ApiKey
$config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setApiKey('X-API-Key', 'YOUR_API_KEY');
// Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
// $config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setApiKeyPrefix('X-API-Key', 'Bearer');

// Configure Bearer authorization: BearerKey
$config = ScrapeBeaver\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new ScrapeBeaver\Api\AccountApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$since = 'since_example'; // string | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
$from = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
$to = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | End of the period, UTC, not included. Needs `from`; now when left out.

try {
    $result = $apiInstance->getUsage($since, $from, $to);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling AccountApi->getUsage: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **since** | **string**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **\DateTime**| Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **\DateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**\ScrapeBeaver\Model\UsageResponse**](../Model/UsageResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
