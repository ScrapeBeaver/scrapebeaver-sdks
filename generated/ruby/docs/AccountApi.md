# ScrapeBeaver::AccountApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_balance**](AccountApi.md#get_balance) | **GET** /v1/account/balance | Credits available |
| [**get_ledger**](AccountApi.md#get_ledger) | **GET** /v1/account/ledger | Credit history |


## get_balance

> <BalanceResponse> get_balance

Credits available

Paid credits left, credits held for running work, the month's allowance and use, what fits now.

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
  # Credits available
  result = api_instance.get_balance
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_balance: #{e}"
end
```

#### Using the get_balance_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<BalanceResponse>, Integer, Hash)> get_balance_with_http_info

```ruby
begin
  # Credits available
  data, status_code, headers = api_instance.get_balance_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <BalanceResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_balance_with_http_info: #{e}"
end
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**BalanceResponse**](BalanceResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## get_ledger

> <LedgerResponse> get_ledger(opts)

Credit history

The account's credit history, newest first: paid periods, refunds, operators' grants, charges.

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
  product: 'product_example', # String | 
  since: Time.parse('2013-10-20T19:20:30+01:00'), # Time | 
  cursor: 'cursor_example', # String | 
  limit: 56 # Integer | 
}

begin
  # Credit history
  result = api_instance.get_ledger(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_ledger: #{e}"
end
```

#### Using the get_ledger_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LedgerResponse>, Integer, Hash)> get_ledger_with_http_info(opts)

```ruby
begin
  # Credit history
  data, status_code, headers = api_instance.get_ledger_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LedgerResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling AccountApi->get_ledger_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **product** | **String** |  | [optional] |
| **since** | **Time** |  | [optional] |
| **cursor** | **String** |  | [optional] |
| **limit** | **Integer** |  | [optional][default to 100] |

### Return type

[**LedgerResponse**](LedgerResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

