# ScrapeBeaver::AccountApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**export_usage**](AccountApi.md#export_usage) | **GET** /v1/usage/export | Searches, one row each |
| [**get_limits**](AccountApi.md#get_limits) | **GET** /v1/limits | Limits and what is in use |
| [**get_usage**](AccountApi.md#get_usage) | **GET** /v1/usage | Usage over a period |


## export_usage

> <ExportResponse> export_usage(opts)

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

api_instance = ScrapeBeaver::AccountApi.new
opts = {
  format: 'json', # String | `csv` gives a file; the next cursor is in `X-Next-Cursor`.
  cursor: 'cursor_example', # String | 
  limit: 56, # Integer | Searches per page.
  order: 'asc', # String | `asc`: oldest first. `desc`: newest first.
  since: 'since_example', # String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
  from: Time.parse('2013-10-20T19:20:30+01:00'), # Time | Start of the period, UTC, ISO 8601. Instead of `since`.
  to: Time.parse('2013-10-20T19:20:30+01:00') # Time | End of the period, UTC, not included. Needs `from`; now when left out.
}

begin
  # Searches, one row each
  result = api_instance.export_usage(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->export_usage: #{e}"
end
```

#### Using the export_usage_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ExportResponse>, Integer, Hash)> export_usage_with_http_info(opts)

```ruby
begin
  # Searches, one row each
  data, status_code, headers = api_instance.export_usage_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ExportResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->export_usage_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **format** | **String** | &#x60;csv&#x60; gives a file; the next cursor is in &#x60;X-Next-Cursor&#x60;. | [optional][default to &#39;json&#39;] |
| **cursor** | **String** |  | [optional] |
| **limit** | **Integer** | Searches per page. | [optional][default to 200] |
| **order** | **String** | &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional][default to &#39;asc&#39;] |
| **since** | **String** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **Time** | Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **Time** | End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**ExportResponse**](ExportResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## get_limits

> <ClientLimitsResponse> get_limits

Limits and what is in use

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

api_instance = ScrapeBeaver::AccountApi.new

begin
  # Limits and what is in use
  result = api_instance.get_limits
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_limits: #{e}"
end
```

#### Using the get_limits_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ClientLimitsResponse>, Integer, Hash)> get_limits_with_http_info

```ruby
begin
  # Limits and what is in use
  data, status_code, headers = api_instance.get_limits_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ClientLimitsResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_limits_with_http_info: #{e}"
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


## get_usage

> <UsageResponse> get_usage(opts)

Usage over a period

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

api_instance = ScrapeBeaver::AccountApi.new
opts = {
  since: 'since_example', # String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default `24h`.
  from: Time.parse('2013-10-20T19:20:30+01:00'), # Time | Start of the period, UTC, ISO 8601. Instead of `since`.
  to: Time.parse('2013-10-20T19:20:30+01:00') # Time | End of the period, UTC, not included. Needs `from`; now when left out.
}

begin
  # Usage over a period
  result = api_instance.get_usage(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_usage: #{e}"
end
```

#### Using the get_usage_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<UsageResponse>, Integer, Hash)> get_usage_with_http_info(opts)

```ruby
begin
  # Usage over a period
  data, status_code, headers = api_instance.get_usage_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <UsageResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_usage_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **since** | **String** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default &#x60;24h&#x60;. | [optional] |
| **from** | **Time** | Start of the period, UTC, ISO 8601. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **Time** | End of the period, UTC, not included. Needs &#x60;from&#x60;; now when left out. | [optional] |

### Return type

[**UsageResponse**](UsageResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

