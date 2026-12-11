# ScrapeBeaver\LLMApi



All URIs are relative to https://api.scrapebeaver.com, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**cancelLlmTask()**](LLMApi.md#cancelLlmTask) | **POST** /v1/llm/tasks/{task_id}/cancel | Cancel a task that has not finished |
| [**createLlmTask()**](LLMApi.md#createLlmTask) | **POST** /v1/llm/{engine}/tasks | Ask one prompt to one engine |
| [**createLlmTasks()**](LLMApi.md#createLlmTasks) | **POST** /v1/llm/{engine}/tasks/bulk | Submit up to 500 prompts to one engine |
| [**exportLlmUsage()**](LLMApi.md#exportLlmUsage) | **GET** /v1/llm/usage/export | Tasks, one row each |
| [**getLlmLimits()**](LLMApi.md#getLlmLimits) | **GET** /v1/llm/limits | LLM limits and what is in use |
| [**getLlmTask()**](LLMApi.md#getLlmTask) | **GET** /v1/llm/tasks/{task_id} | One task, finished or not |
| [**getLlmUsage()**](LLMApi.md#getLlmUsage) | **GET** /v1/llm/usage | LLM usage over a period |
| [**listLlmEngines()**](LLMApi.md#listLlmEngines) | **GET** /v1/llm/engines | Engines available now, with price and typical time |
| [**listLlmTasks()**](LLMApi.md#listLlmTasks) | **GET** /v1/llm/tasks | Tasks, newest first |


## `cancelLlmTask()`

```php
cancelLlmTask($task_id): \ScrapeBeaver\Model\LlmTask
```

Cancel a task that has not finished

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$task_id = 'task_id_example'; // string

try {
    $result = $apiInstance->cancelLlmTask($task_id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->cancelLlmTask: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **task_id** | **string**|  | |

### Return type

[**\ScrapeBeaver\Model\LlmTask**](../Model/LlmTask.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `createLlmTask()`

```php
createLlmTask($engine, $llm_task_request, $idempotency_key): \ScrapeBeaver\Model\LlmTask
```

Ask one prompt to one engine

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$engine = 'engine_example'; // string
$llm_task_request = new \ScrapeBeaver\Model\LlmTaskRequest(); // \ScrapeBeaver\Model\LlmTaskRequest
$idempotency_key = 'idempotency_key_example'; // string

try {
    $result = $apiInstance->createLlmTask($engine, $llm_task_request, $idempotency_key);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->createLlmTask: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **engine** | **string**|  | |
| **llm_task_request** | [**\ScrapeBeaver\Model\LlmTaskRequest**](../Model/LlmTaskRequest.md)|  | |
| **idempotency_key** | **string**|  | [optional] |

### Return type

[**\ScrapeBeaver\Model\LlmTask**](../Model/LlmTask.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `createLlmTasks()`

```php
createLlmTasks($engine, $llm_bulk_request): \ScrapeBeaver\Model\LlmBulkResponse
```

Submit up to 500 prompts to one engine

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$engine = 'engine_example'; // string
$llm_bulk_request = new \ScrapeBeaver\Model\LlmBulkRequest(); // \ScrapeBeaver\Model\LlmBulkRequest

try {
    $result = $apiInstance->createLlmTasks($engine, $llm_bulk_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->createLlmTasks: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **engine** | **string**|  | |
| **llm_bulk_request** | [**\ScrapeBeaver\Model\LlmBulkRequest**](../Model/LlmBulkRequest.md)|  | |

### Return type

[**\ScrapeBeaver\Model\LlmBulkResponse**](../Model/LlmBulkResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `exportLlmUsage()`

```php
exportLlmUsage($format, $cursor, $limit, $order, $status, $since, $from, $to): \ScrapeBeaver\Model\LlmUsageExport
```

Tasks, one row each

The tasks created in the period, one row each, a page at a time.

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$format = 'json'; // string | `csv`: a file, the next cursor in `X-Next-Cursor`.
$cursor = 'cursor_example'; // string
$limit = 200; // int | Tasks per page.
$order = 'asc'; // string | `asc`: oldest first. `desc`: newest first.
$status = array('status_example'); // string[] | Only these statuses; `in_progress`: queued and running.
$since = 'since_example'; // string | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
$from = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | Start of the period, UTC. Instead of `since`.
$to = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | End of the period, UTC, not included. Needs `from`; default now.

try {
    $result = $apiInstance->exportLlmUsage($format, $cursor, $limit, $order, $status, $since, $from, $to);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->exportLlmUsage: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **format** | **string**| &#x60;csv&#x60;: a file, the next cursor in &#x60;X-Next-Cursor&#x60;. | [optional] [default to &#39;json&#39;] |
| **cursor** | **string**|  | [optional] |
| **limit** | **int**| Tasks per page. | [optional] [default to 200] |
| **order** | **string**| &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to &#39;asc&#39;] |
| **status** | [**string[]**](../Model/string.md)| Only these statuses; &#x60;in_progress&#x60;: queued and running. | [optional] |
| **since** | **string**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **\DateTime**| Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **\DateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

[**\ScrapeBeaver\Model\LlmUsageExport**](../Model/LlmUsageExport.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getLlmLimits()`

```php
getLlmLimits(): \ScrapeBeaver\Model\LlmLimitsResponse
```

LLM limits and what is in use

The account's limits, and what it has in use now.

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $result = $apiInstance->getLlmLimits();
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->getLlmLimits: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**\ScrapeBeaver\Model\LlmLimitsResponse**](../Model/LlmLimitsResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getLlmTask()`

```php
getLlmTask($task_id, $wait_seconds): \ScrapeBeaver\Model\LlmTask
```

One task, finished or not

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$task_id = 'task_id_example'; // string
$wait_seconds = 0; // int

try {
    $result = $apiInstance->getLlmTask($task_id, $wait_seconds);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->getLlmTask: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **task_id** | **string**|  | |
| **wait_seconds** | **int**|  | [optional] [default to 0] |

### Return type

[**\ScrapeBeaver\Model\LlmTask**](../Model/LlmTask.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getLlmUsage()`

```php
getLlmUsage($since, $from, $to): \ScrapeBeaver\Model\LlmUsageResponse
```

LLM usage over a period

Tasks created in the period, in total, per engine and per key.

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$since = 'since_example'; // string | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
$from = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | Start of the period, UTC. Instead of `since`.
$to = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | End of the period, UTC, not included. Needs `from`; default now.

try {
    $result = $apiInstance->getLlmUsage($since, $from, $to);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->getLlmUsage: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **since** | **string**| How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **\DateTime**| Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **\DateTime**| End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

[**\ScrapeBeaver\Model\LlmUsageResponse**](../Model/LlmUsageResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `listLlmEngines()`

```php
listLlmEngines(): \ScrapeBeaver\Model\LlmEngineList
```

Engines available now, with price and typical time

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $result = $apiInstance->listLlmEngines();
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->listLlmEngines: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**\ScrapeBeaver\Model\LlmEngineList**](../Model/LlmEngineList.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `listLlmTasks()`

```php
listLlmTasks($engine, $status, $tag, $since, $cursor, $limit): \ScrapeBeaver\Model\LlmTaskPage
```

Tasks, newest first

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


$apiInstance = new ScrapeBeaver\Api\LLMApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$engine = 'engine_example'; // string
$status = 'status_example'; // string
$tag = 'tag_example'; // string
$since = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime
$cursor = 'cursor_example'; // string
$limit = 100; // int

try {
    $result = $apiInstance->listLlmTasks($engine, $status, $tag, $since, $cursor, $limit);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling LLMApi->listLlmTasks: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **engine** | **string**|  | [optional] |
| **status** | **string**|  | [optional] |
| **tag** | **string**|  | [optional] |
| **since** | **\DateTime**|  | [optional] |
| **cursor** | **string**|  | [optional] |
| **limit** | **int**|  | [optional] [default to 100] |

### Return type

[**\ScrapeBeaver\Model\LlmTaskPage**](../Model/LlmTaskPage.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
