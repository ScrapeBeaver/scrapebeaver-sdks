# ScrapeBeaver\SearchApi



All URIs are relative to https://api.scrapebeaver.com, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**exportSearchUsage()**](SearchApi.md#exportSearchUsage) | **GET** /v1/search/usage/export | Searches, one row each |
| [**getResolvedLinks()**](SearchApi.md#getResolvedLinks) | **GET** /v1/resolve/{search_id} | Pending links resolved so far |
| [**getSearchLimits()**](SearchApi.md#getSearchLimits) | **GET** /v1/search/limits | Search limits and what is in use |
| [**getSearchUsage()**](SearchApi.md#getSearchUsage) | **GET** /v1/search/usage | Search usage over a period |
| [**resolveLinks()**](SearchApi.md#resolveLinks) | **POST** /v1/resolve | Resolve pending links |
| [**search()**](SearchApi.md#search) | **POST** /v1/search/light | Google Search |
| [**searchAiOverview()**](SearchApi.md#searchAiOverview) | **POST** /v1/search/ai-overview | Google AI Overview |
| [**searchImages()**](SearchApi.md#searchImages) | **POST** /v1/search/images | Google Images |
| [**searchNews()**](SearchApi.md#searchNews) | **POST** /v1/search/news | Google News |
| [**searchVideos()**](SearchApi.md#searchVideos) | **POST** /v1/search/videos | Google Videos |


## `exportSearchUsage()`

```php
exportSearchUsage($format, $cursor, $limit, $order, $since, $from, $to): \ScrapeBeaver\Model\ExportResponse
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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$format = 'json'; // string | `csv` gives a file; the next cursor is in `X-Next-Cursor`.
$cursor = 'cursor_example'; // string
$limit = 200; // int | Searches per page.
$order = 'asc'; // string | `asc`: oldest first. `desc`: newest first.
$since = 'since_example'; // string | How far back from now, within the last 24 hours: a number and `m` or `h`, e.g. `90m`, `6h`, `24h`. Default `24h`.
$from = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
$to = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | End of the period, UTC, not included. Needs `from`; now when left out.

try {
    $result = $apiInstance->exportSearchUsage($format, $cursor, $limit, $order, $since, $from, $to);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->exportSearchUsage: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **format** | **string**| &#x60;csv&#x60; gives a file; the next cursor is in &#x60;X-Next-Cursor&#x60;. | [optional] [default to &#39;json&#39;] |
| **cursor** | **string**|  | [optional] |
| **limit** | **int**| Searches per page. | [optional] [default to 200] |
| **order** | **string**| &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional] [default to &#39;asc&#39;] |
| **since** | **string**| How far back from now, within the last 24 hours: a number and &#x60;m&#x60; or &#x60;h&#x60;, e.g. &#x60;90m&#x60;, &#x60;6h&#x60;, &#x60;24h&#x60;. Default &#x60;24h&#x60;. | [optional] |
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

## `getResolvedLinks()`

```php
getResolvedLinks($search_id): \ScrapeBeaver\Model\ResolveResponse
```

Pending links resolved so far

What a search's `/goto` links resolved to so far.  Reads what is there; Google is not asked. The links queued by `POST /v1/resolve`, each with its address or `null`: `pending` while some are still being resolved (read again after `retry_after`), `complete` once every one has its answer. Without a `POST /v1/resolve`, every `/goto` link of the search and `not_requested`. Free.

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$search_id = 'search_id_example'; // string

try {
    $result = $apiInstance->getResolvedLinks($search_id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->getResolvedLinks: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **search_id** | **string**|  | |

### Return type

[**\ScrapeBeaver\Model\ResolveResponse**](../Model/ResolveResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getSearchLimits()`

```php
getSearchLimits(): \ScrapeBeaver\Model\ClientLimitsResponse
```

Search limits and what is in use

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $result = $apiInstance->getSearchLimits();
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->getSearchLimits: ', $e->getMessage(), PHP_EOL;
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

## `getSearchUsage()`

```php
getSearchUsage($since, $from, $to): \ScrapeBeaver\Model\UsageResponse
```

Search usage over a period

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$since = 'since_example'; // string | How far back from now, within the last 24 hours: a number and `m` or `h`, e.g. `90m`, `6h`, `24h`. Default `24h`.
$from = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | Start of the period, UTC, ISO 8601. Instead of `since`.
$to = new \DateTime('2013-10-20T19:20:30+01:00'); // \DateTime | End of the period, UTC, not included. Needs `from`; now when left out.

try {
    $result = $apiInstance->getSearchUsage($since, $from, $to);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->getSearchUsage: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **since** | **string**| How far back from now, within the last 24 hours: a number and &#x60;m&#x60; or &#x60;h&#x60;, e.g. &#x60;90m&#x60;, &#x60;6h&#x60;, &#x60;24h&#x60;. Default &#x60;24h&#x60;. | [optional] |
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

## `resolveLinks()`

```php
resolveLinks($resolve_request): \ScrapeBeaver\Model\ResolveResponse
```

Resolve pending links

Resolve a search's `/goto` links: queued, answered at once.  Make it right after the search (`search_metadata.resolve_after` is 0): Google holds a results page's `/goto` links for a while, and the addresses come in one by one as each hold ends: the first in about a second, all of a page's in 40-75 s. This call queues them and answers at once: `202` with `pending` and `retry_after`; `GET /v1/resolve/{id}` shows each address as soon as it is found. A rare link Google still holds after that is answered once its page's hold is over, ~150 s after the search. Links already resolved are answered with their address, and a call for only those is `200` `complete`. With `wait: true` the call is held until the links are resolved, 40 s at most: usually a page's first half, the rest read with `GET`. An address found is kept with the search: a repeat of the search's `request_id` returns it too. Only links the search returned can be asked. Free: not counted as a search.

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$resolve_request = new \ScrapeBeaver\Model\ResolveRequest(); // \ScrapeBeaver\Model\ResolveRequest

try {
    $result = $apiInstance->resolveLinks($resolve_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->resolveLinks: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **resolve_request** | [**\ScrapeBeaver\Model\ResolveRequest**](../Model/ResolveRequest.md)|  | |

### Return type

[**\ScrapeBeaver\Model\ResolveResponse**](../Model/ResolveResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `search()`

```php
search($light_search_request): \ScrapeBeaver\Model\LightSearchResponse
```

Google Search

Google's results page for a query: organic results and Google's main blocks, as JSON, HTML or both. With `pages`, several pages of the search in one call.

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$light_search_request = new \ScrapeBeaver\Model\LightSearchRequest(); // \ScrapeBeaver\Model\LightSearchRequest

try {
    $result = $apiInstance->search($light_search_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->search: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **light_search_request** | [**\ScrapeBeaver\Model\LightSearchRequest**](../Model/LightSearchRequest.md)|  | |

### Return type

[**\ScrapeBeaver\Model\LightSearchResponse**](../Model/LightSearchResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`, `text/html`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `searchAiOverview()`

```php
searchAiOverview($ai_overview_request): \ScrapeBeaver\Model\AiOverviewSearchResponse
```

Google AI Overview

The AI Overview of a search: the text Google writes above its results, with the pages it cites.  A light search asked for its overview, answered with that alone: where the overview is in the results page it is read from it, and where Google loads it after the page it is asked for too, which can add a few seconds. Google writes one for some queries only, so `ai_overview` is absent where it gave none; the request is counted as a search is either way (1 credit when the results page came), since the page was asked and read.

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$ai_overview_request = new \ScrapeBeaver\Model\AiOverviewRequest(); // \ScrapeBeaver\Model\AiOverviewRequest

try {
    $result = $apiInstance->searchAiOverview($ai_overview_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->searchAiOverview: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **ai_overview_request** | [**\ScrapeBeaver\Model\AiOverviewRequest**](../Model/AiOverviewRequest.md)|  | |

### Return type

[**\ScrapeBeaver\Model\AiOverviewSearchResponse**](../Model/AiOverviewSearchResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `searchImages()`

```php
searchImages($images_search_request): \ScrapeBeaver\Model\ImagesSearchResponse
```

Google Images

Google Images: the Images tab of a search, each image with its own address, its size, Google's small copy and the page it is on.  The tab's first page, about a hundred images, fetched with a plain request through one of the service's sessions. Counted on the account's limits, and against the plan for 2 credits when it answers with images (the page is several times a search's in size); a failed one costs nothing. A query Google has no images for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$images_search_request = new \ScrapeBeaver\Model\ImagesSearchRequest(); // \ScrapeBeaver\Model\ImagesSearchRequest

try {
    $result = $apiInstance->searchImages($images_search_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->searchImages: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **images_search_request** | [**\ScrapeBeaver\Model\ImagesSearchRequest**](../Model/ImagesSearchRequest.md)|  | |

### Return type

[**\ScrapeBeaver\Model\ImagesSearchResponse**](../Model/ImagesSearchResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`, `text/html`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `searchNews()`

```php
searchNews($news_search_request): \ScrapeBeaver\Model\NewsSearchResponse
```

Google News

Google News: the News tab of a search, as articles with their publisher and the time they were published.  One page of about ten articles a request, fetched with a plain request through one of the service's sessions. Counted on the light tier's limits, and against the plan as a search is: an answered request with articles counts, a failed one does not. A query Google has no news for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$news_search_request = new \ScrapeBeaver\Model\NewsSearchRequest(); // \ScrapeBeaver\Model\NewsSearchRequest

try {
    $result = $apiInstance->searchNews($news_search_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->searchNews: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **news_search_request** | [**\ScrapeBeaver\Model\NewsSearchRequest**](../Model/NewsSearchRequest.md)|  | |

### Return type

[**\ScrapeBeaver\Model\NewsSearchResponse**](../Model/NewsSearchResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`, `text/html`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `searchVideos()`

```php
searchVideos($videos_search_request): \ScrapeBeaver\Model\VideosSearchResponse
```

Google Videos

Google Videos: the Videos tab of a search, as videos with their platform, channel, age and length.  One page of about ten videos a request, fetched with a plain request through one of the service's sessions. Counted on the account's limits, and against the plan for 1 credit when it answers with videos; a failed one costs nothing. A query Google has no videos for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.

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


$apiInstance = new ScrapeBeaver\Api\SearchApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$videos_search_request = new \ScrapeBeaver\Model\VideosSearchRequest(); // \ScrapeBeaver\Model\VideosSearchRequest

try {
    $result = $apiInstance->searchVideos($videos_search_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling SearchApi->searchVideos: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **videos_search_request** | [**\ScrapeBeaver\Model\VideosSearchRequest**](../Model/VideosSearchRequest.md)|  | |

### Return type

[**\ScrapeBeaver\Model\VideosSearchResponse**](../Model/VideosSearchResponse.md)

### Authorization

[ApiKey](../../README.md#ApiKey), [BearerKey](../../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`, `text/html`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
