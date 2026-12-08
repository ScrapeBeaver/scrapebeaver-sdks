# ScrapeBeaver::SearchApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**resolve_links**](SearchApi.md#resolve_links) | **POST** /v1/resolve | Resolve pending links |
| [**search**](SearchApi.md#search) | **POST** /v1/search/light | Google Search |
| [**search_ai_overview**](SearchApi.md#search_ai_overview) | **POST** /v1/search/ai-overview | Google AI Overview |
| [**search_images**](SearchApi.md#search_images) | **POST** /v1/search/images | Google Images |
| [**search_news**](SearchApi.md#search_news) | **POST** /v1/search/news | Google News |
| [**search_videos**](SearchApi.md#search_videos) | **POST** /v1/search/videos | Google Videos |


## resolve_links

> <ResolveResponse> resolve_links(resolve_request)

Resolve pending links

The addresses behind a search's `/goto` links.  Google lets a results page's `/goto` links through about 150 s after the search (the search's `search_metadata.resolve_after`). Called before, the answer is `pending` with `retry_after`, and nothing is asked; with `wait: true` the call is held open until then. Called after, each link is asked once, and the answer is `complete`, or `partial` when some ran out of time. An address found is kept with the search: a later call, and a repeat of the search's `request_id`, return it without asking Google again. Only links the search returned can be asked. Free: not counted as a search.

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

