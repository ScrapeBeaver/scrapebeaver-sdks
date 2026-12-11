# ScrapeBeaver::SearchApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**export_search_usage**](SearchApi.md#export_search_usage) | **GET** /v1/search/usage/export | Searches, one row each |
| [**get_resolved_links**](SearchApi.md#get_resolved_links) | **GET** /v1/resolve/{search_id} | Pending links resolved so far |
| [**get_search_limits**](SearchApi.md#get_search_limits) | **GET** /v1/search/limits | Search limits and what is in use |
| [**get_search_usage**](SearchApi.md#get_search_usage) | **GET** /v1/search/usage | Search usage over a period |
| [**resolve_links**](SearchApi.md#resolve_links) | **POST** /v1/resolve | Resolve pending links |
| [**search**](SearchApi.md#search) | **POST** /v1/search/light | Google Search |
| [**search_ai_overview**](SearchApi.md#search_ai_overview) | **POST** /v1/search/ai-overview | Google AI Overview |
| [**search_images**](SearchApi.md#search_images) | **POST** /v1/search/images | Google Images |
| [**search_news**](SearchApi.md#search_news) | **POST** /v1/search/news | Google News |
| [**search_videos**](SearchApi.md#search_videos) | **POST** /v1/search/videos | Google Videos |


## export_search_usage

> <ExportResponse> export_search_usage(opts)

Searches, one row each

The caller's searches over a period within the last 24 hours, one row each.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
opts = {
  format: 'json', # String | `csv` gives a file; the next cursor is in `X-Next-Cursor`.
  cursor: 'cursor_example', # String | 
  limit: 56, # Integer | Searches per page.
  order: 'asc', # String | `asc`: oldest first. `desc`: newest first.
  since: 'since_example', # String | How far back from now, within the last 24 hours: a number and `m` or `h`, e.g. `90m`, `6h`, `24h`. Default `24h`.
  from: Time.parse('2013-10-20T19:20:30+01:00'), # Time | Start of the period, UTC, ISO 8601. Instead of `since`.
  to: Time.parse('2013-10-20T19:20:30+01:00') # Time | End of the period, UTC, not included. Needs `from`; now when left out.
}

begin
  # Searches, one row each
  result = api_instance.export_search_usage(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->export_search_usage: #{e}"
end
```

#### Using the export_search_usage_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ExportResponse>, Integer, Hash)> export_search_usage_with_http_info(opts)

```ruby
begin
  # Searches, one row each
  data, status_code, headers = api_instance.export_search_usage_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ExportResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->export_search_usage_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **format** | **String** | &#x60;csv&#x60; gives a file; the next cursor is in &#x60;X-Next-Cursor&#x60;. | [optional][default to &#39;json&#39;] |
| **cursor** | **String** |  | [optional] |
| **limit** | **Integer** | Searches per page. | [optional][default to 200] |
| **order** | **String** | &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional][default to &#39;asc&#39;] |
| **since** | **String** | How far back from now, within the last 24 hours: a number and &#x60;m&#x60; or &#x60;h&#x60;, e.g. &#x60;90m&#x60;, &#x60;6h&#x60;, &#x60;24h&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **Time** | Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **Time** | End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**ExportResponse**](ExportResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## get_resolved_links

> <ResolveResponse> get_resolved_links(search_id)

Pending links resolved so far

What a search's `/goto` links resolved to so far.  Reads what is there; Google is not asked. The links queued by `POST /v1/resolve`, each with its address or `null`: `pending` while some are still being resolved (read again after `retry_after`), `complete` once every one has its answer. Without a `POST /v1/resolve`, every `/goto` link of the search and `not_requested`. Free.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
search_id = 'search_id_example' # String | 

begin
  # Pending links resolved so far
  result = api_instance.get_resolved_links(search_id)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->get_resolved_links: #{e}"
end
```

#### Using the get_resolved_links_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ResolveResponse>, Integer, Hash)> get_resolved_links_with_http_info(search_id)

```ruby
begin
  # Pending links resolved so far
  data, status_code, headers = api_instance.get_resolved_links_with_http_info(search_id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ResolveResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->get_resolved_links_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **search_id** | **String** |  |  |

### Return type

[**ResolveResponse**](ResolveResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## get_search_limits

> <ClientLimitsResponse> get_search_limits

Search limits and what is in use

The caller's limits and, with limits enforced, what it has in use right now: the account's, which every request counts on, and the caps of the two endpoints that have one.  Not a search: it is not counted and changes nothing. While limits are not enforced the live numbers are null, as they are when the limit store does not answer.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new

begin
  # Search limits and what is in use
  result = api_instance.get_search_limits
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->get_search_limits: #{e}"
end
```

#### Using the get_search_limits_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ClientLimitsResponse>, Integer, Hash)> get_search_limits_with_http_info

```ruby
begin
  # Search limits and what is in use
  data, status_code, headers = api_instance.get_search_limits_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ClientLimitsResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->get_search_limits_with_http_info: #{e}"
end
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


## get_search_usage

> <UsageResponse> get_search_usage(opts)

Search usage over a period

How much the caller's client used over a period within the last 24 hours, per tier and per key.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
opts = {
  since: 'since_example', # String | How far back from now, within the last 24 hours: a number and `m` or `h`, e.g. `90m`, `6h`, `24h`. Default `24h`.
  from: Time.parse('2013-10-20T19:20:30+01:00'), # Time | Start of the period, UTC, ISO 8601. Instead of `since`.
  to: Time.parse('2013-10-20T19:20:30+01:00') # Time | End of the period, UTC, not included. Needs `from`; now when left out.
}

begin
  # Search usage over a period
  result = api_instance.get_search_usage(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->get_search_usage: #{e}"
end
```

#### Using the get_search_usage_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<UsageResponse>, Integer, Hash)> get_search_usage_with_http_info(opts)

```ruby
begin
  # Search usage over a period
  data, status_code, headers = api_instance.get_search_usage_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <UsageResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->get_search_usage_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **since** | **String** | How far back from now, within the last 24 hours: a number and &#x60;m&#x60; or &#x60;h&#x60;, e.g. &#x60;90m&#x60;, &#x60;6h&#x60;, &#x60;24h&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **Time** | Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **Time** | End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**UsageResponse**](UsageResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## resolve_links

> <ResolveResponse> resolve_links(resolve_request)

Resolve pending links

Resolve a search's `/goto` links: queued, answered at once.  Make it right after the search (`search_metadata.resolve_after` is 0): Google holds a results page's `/goto` links for a while, and the addresses come in one by one as each hold ends: the first in about a second, all of a page's in 40-75 s. This call queues them and answers at once: `202` with `pending` and `retry_after`; `GET /v1/resolve/{id}` shows each address as soon as it is found. A rare link Google still holds after that is answered once its page's hold is over, ~150 s after the search. Links already resolved are answered with their address, and a call for only those is `200` `complete`. With `wait: true` the call is held until the links are resolved, 40 s at most: usually a page's first half, the rest read with `GET`. An address found is kept with the search: a repeat of the search's `request_id` returns it too. Only links the search returned can be asked. Free: not counted as a search.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
resolve_request = ScrapeBeaver::ResolveRequest.new({id: 'id_example'}) # ResolveRequest | 

begin
  # Resolve pending links
  result = api_instance.resolve_links(resolve_request)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->resolve_links: #{e}"
end
```

#### Using the resolve_links_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ResolveResponse>, Integer, Hash)> resolve_links_with_http_info(resolve_request)

```ruby
begin
  # Resolve pending links
  data, status_code, headers = api_instance.resolve_links_with_http_info(resolve_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ResolveResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->resolve_links_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **resolve_request** | [**ResolveRequest**](ResolveRequest.md) |  |  |

### Return type

[**ResolveResponse**](ResolveResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json


## search

> <LightSearchResponse> search(light_search_request)

Google Search

Google's results page for a query: organic results and Google's main blocks, as JSON, HTML or both. With `pages`, several pages of the search in one call.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
light_search_request = ScrapeBeaver::LightSearchRequest.new # LightSearchRequest | 

begin
  # Google Search
  result = api_instance.search(light_search_request)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search: #{e}"
end
```

#### Using the search_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LightSearchResponse>, Integer, Hash)> search_with_http_info(light_search_request)

```ruby
begin
  # Google Search
  data, status_code, headers = api_instance.search_with_http_info(light_search_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LightSearchResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **light_search_request** | [**LightSearchRequest**](LightSearchRequest.md) |  |  |

### Return type

[**LightSearchResponse**](LightSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, text/html


## search_ai_overview

> <AiOverviewSearchResponse> search_ai_overview(ai_overview_request)

Google AI Overview

The AI Overview of a search: the text Google writes above its results, with the pages it cites.  A light search asked for its overview, answered with that alone: where the overview is in the results page it is read from it, and where Google loads it after the page it is asked for too, which can add a few seconds. Google writes one for some queries only, so `ai_overview` is absent where it gave none; the request is counted as a search is either way (1 credit when the results page came), since the page was asked and read.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
ai_overview_request = ScrapeBeaver::AiOverviewRequest.new({query: 'query_example'}) # AiOverviewRequest | 

begin
  # Google AI Overview
  result = api_instance.search_ai_overview(ai_overview_request)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_ai_overview: #{e}"
end
```

#### Using the search_ai_overview_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<AiOverviewSearchResponse>, Integer, Hash)> search_ai_overview_with_http_info(ai_overview_request)

```ruby
begin
  # Google AI Overview
  data, status_code, headers = api_instance.search_ai_overview_with_http_info(ai_overview_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <AiOverviewSearchResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_ai_overview_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **ai_overview_request** | [**AiOverviewRequest**](AiOverviewRequest.md) |  |  |

### Return type

[**AiOverviewSearchResponse**](AiOverviewSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json


## search_images

> <ImagesSearchResponse> search_images(images_search_request)

Google Images

Google Images: the Images tab of a search, each image with its own address, its size, Google's small copy and the page it is on.  The tab's first page, about a hundred images, fetched with a plain request through one of the service's sessions. Counted on the account's limits, and against the plan for 2 credits when it answers with images (the page is several times a search's in size); a failed one costs nothing. A query Google has no images for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
images_search_request = ScrapeBeaver::ImagesSearchRequest.new({query: 'query_example'}) # ImagesSearchRequest | 

begin
  # Google Images
  result = api_instance.search_images(images_search_request)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_images: #{e}"
end
```

#### Using the search_images_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ImagesSearchResponse>, Integer, Hash)> search_images_with_http_info(images_search_request)

```ruby
begin
  # Google Images
  data, status_code, headers = api_instance.search_images_with_http_info(images_search_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ImagesSearchResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_images_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **images_search_request** | [**ImagesSearchRequest**](ImagesSearchRequest.md) |  |  |

### Return type

[**ImagesSearchResponse**](ImagesSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, text/html


## search_news

> <NewsSearchResponse> search_news(news_search_request)

Google News

Google News: the News tab of a search, as articles with their publisher and the time they were published.  One page of about ten articles a request, fetched with a plain request through one of the service's sessions. Counted on the light tier's limits, and against the plan as a search is: an answered request with articles counts, a failed one does not. A query Google has no news for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
news_search_request = ScrapeBeaver::NewsSearchRequest.new({query: 'query_example'}) # NewsSearchRequest | 

begin
  # Google News
  result = api_instance.search_news(news_search_request)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_news: #{e}"
end
```

#### Using the search_news_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<NewsSearchResponse>, Integer, Hash)> search_news_with_http_info(news_search_request)

```ruby
begin
  # Google News
  data, status_code, headers = api_instance.search_news_with_http_info(news_search_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <NewsSearchResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_news_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **news_search_request** | [**NewsSearchRequest**](NewsSearchRequest.md) |  |  |

### Return type

[**NewsSearchResponse**](NewsSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, text/html


## search_videos

> <VideosSearchResponse> search_videos(videos_search_request)

Google Videos

Google Videos: the Videos tab of a search, as videos with their platform, channel, age and length.  One page of about ten videos a request, fetched with a plain request through one of the service's sessions. Counted on the account's limits, and against the plan for 1 credit when it answers with videos; a failed one costs nothing. A query Google has no videos for is a failed one (502, `empty`). A repeated `request_id` is answered from storage.

### Examples

```ruby
require 'time'
require 'scrapebeaver'
# setup authorization
ScrapeBeaver.configure do |config|
  # Configure API key authorization: ApiKey
  config.api_key['X-API-Key'] = 'YOUR API KEY'
  # Uncomment the following line to set a prefix for the API key, e.g. 'Bearer' (defaults to nil)
  # config.api_key_prefix['X-API-Key'] = 'Bearer'

  # Configure Bearer authorization: BearerKey
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = ScrapeBeaver::SearchApi.new
videos_search_request = ScrapeBeaver::VideosSearchRequest.new({query: 'query_example'}) # VideosSearchRequest | 

begin
  # Google Videos
  result = api_instance.search_videos(videos_search_request)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_videos: #{e}"
end
```

#### Using the search_videos_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<VideosSearchResponse>, Integer, Hash)> search_videos_with_http_info(videos_search_request)

```ruby
begin
  # Google Videos
  data, status_code, headers = api_instance.search_videos_with_http_info(videos_search_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <VideosSearchResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling SearchApi->search_videos_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **videos_search_request** | [**VideosSearchRequest**](VideosSearchRequest.md) |  |  |

### Return type

[**VideosSearchResponse**](VideosSearchResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, text/html

