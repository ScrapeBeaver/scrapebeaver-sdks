# ScrapeBeaver\SearchApi



All URIs are relative to https://api.scrapebeaver.com, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**resolveLinks()**](SearchApi.md#resolveLinks) | **POST** /v1/resolve | Resolve pending links |
| [**search()**](SearchApi.md#search) | **POST** /v1/search/light | Google Search |
| [**searchAiOverview()**](SearchApi.md#searchAiOverview) | **POST** /v1/search/ai-overview | Google AI Overview |
| [**searchImages()**](SearchApi.md#searchImages) | **POST** /v1/search/images | Google Images |
| [**searchNews()**](SearchApi.md#searchNews) | **POST** /v1/search/news | Google News |
| [**searchVideos()**](SearchApi.md#searchVideos) | **POST** /v1/search/videos | Google Videos |


## `resolveLinks()`

```php
resolveLinks($resolve_request): \ScrapeBeaver\Model\ResolveResponse
```

Resolve pending links

The addresses behind a search's `/goto` links.  Google lets a results page's `/goto` links through about 150 s after the search (the search's `search_metadata.resolve_after`). Called before, the answer is `pending` with `retry_after`, and nothing is asked; with `wait: true` the call is held open until then. Called after, each link is asked once, and the answer is `complete`, or `partial` when some ran out of time. An address found is kept with the search: a later call, and a repeat of the search's `request_id`, return it without asking Google again. Only links the search returned can be asked. Free: not counted as a search.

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
