# ScrapeBeaver::LLMApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**cancel_llm_task**](LLMApi.md#cancel_llm_task) | **POST** /v1/llm/tasks/{task_id}/cancel | Cancel a task that has not finished |
| [**create_llm_task**](LLMApi.md#create_llm_task) | **POST** /v1/llm/{engine}/tasks | Ask one prompt to one engine |
| [**create_llm_tasks**](LLMApi.md#create_llm_tasks) | **POST** /v1/llm/{engine}/tasks/bulk | Submit up to 500 prompts to one engine |
| [**export_llm_usage**](LLMApi.md#export_llm_usage) | **GET** /v1/llm/usage/export | Tasks, one row each |
| [**get_llm_limits**](LLMApi.md#get_llm_limits) | **GET** /v1/llm/limits | LLM limits and what is in use |
| [**get_llm_task**](LLMApi.md#get_llm_task) | **GET** /v1/llm/tasks/{task_id} | One task, finished or not |
| [**get_llm_usage**](LLMApi.md#get_llm_usage) | **GET** /v1/llm/usage | LLM usage over a period |
| [**list_llm_engines**](LLMApi.md#list_llm_engines) | **GET** /v1/llm/engines | Engines available now, with price and typical time |
| [**list_llm_tasks**](LLMApi.md#list_llm_tasks) | **GET** /v1/llm/tasks | Tasks, newest first |


## cancel_llm_task

> <LlmTask> cancel_llm_task(task_id)

Cancel a task that has not finished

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

api_instance = ScrapeBeaver::LLMApi.new
task_id = 'task_id_example' # String | 

begin
  # Cancel a task that has not finished
  result = api_instance.cancel_llm_task(task_id)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->cancel_llm_task: #{e}"
end
```

#### Using the cancel_llm_task_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmTask>, Integer, Hash)> cancel_llm_task_with_http_info(task_id)

```ruby
begin
  # Cancel a task that has not finished
  data, status_code, headers = api_instance.cancel_llm_task_with_http_info(task_id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmTask>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->cancel_llm_task_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **task_id** | **String** |  |  |

### Return type

[**LlmTask**](LlmTask.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## create_llm_task

> <LlmTask> create_llm_task(engine, llm_task_request, opts)

Ask one prompt to one engine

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

api_instance = ScrapeBeaver::LLMApi.new
engine = 'engine_example' # String | 
llm_task_request = ScrapeBeaver::LlmTaskRequest.new({prompt: 'prompt_example'}) # LlmTaskRequest | 
opts = {
  idempotency_key: 'idempotency_key_example' # String | 
}

begin
  # Ask one prompt to one engine
  result = api_instance.create_llm_task(engine, llm_task_request, opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->create_llm_task: #{e}"
end
```

#### Using the create_llm_task_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmTask>, Integer, Hash)> create_llm_task_with_http_info(engine, llm_task_request, opts)

```ruby
begin
  # Ask one prompt to one engine
  data, status_code, headers = api_instance.create_llm_task_with_http_info(engine, llm_task_request, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmTask>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->create_llm_task_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **engine** | **String** |  |  |
| **llm_task_request** | [**LlmTaskRequest**](LlmTaskRequest.md) |  |  |
| **idempotency_key** | **String** |  | [optional] |

### Return type

[**LlmTask**](LlmTask.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json


## create_llm_tasks

> <LlmBulkResponse> create_llm_tasks(engine, llm_bulk_request)

Submit up to 500 prompts to one engine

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

api_instance = ScrapeBeaver::LLMApi.new
engine = 'engine_example' # String | 
llm_bulk_request = ScrapeBeaver::LlmBulkRequest.new({items: [ScrapeBeaver::LlmBulkItem.new({prompt: 'prompt_example'})]}) # LlmBulkRequest | 

begin
  # Submit up to 500 prompts to one engine
  result = api_instance.create_llm_tasks(engine, llm_bulk_request)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->create_llm_tasks: #{e}"
end
```

#### Using the create_llm_tasks_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmBulkResponse>, Integer, Hash)> create_llm_tasks_with_http_info(engine, llm_bulk_request)

```ruby
begin
  # Submit up to 500 prompts to one engine
  data, status_code, headers = api_instance.create_llm_tasks_with_http_info(engine, llm_bulk_request)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmBulkResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->create_llm_tasks_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **engine** | **String** |  |  |
| **llm_bulk_request** | [**LlmBulkRequest**](LlmBulkRequest.md) |  |  |

### Return type

[**LlmBulkResponse**](LlmBulkResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json


## export_llm_usage

> <LlmUsageExport> export_llm_usage(opts)

Tasks, one row each

The tasks created in the period, one row each, a page at a time.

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

api_instance = ScrapeBeaver::LLMApi.new
opts = {
  format: 'json', # String | `csv`: a file, the next cursor in `X-Next-Cursor`.
  cursor: 'cursor_example', # String | 
  limit: 56, # Integer | Tasks per page.
  order: 'asc', # String | `asc`: oldest first. `desc`: newest first.
  status: ['inner_example'], # Array<String> | Only these statuses; `in_progress`: queued and running.
  since: 'since_example', # String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
  from: Time.parse('2013-10-20T19:20:30+01:00'), # Time | Start of the period, UTC. Instead of `since`.
  to: Time.parse('2013-10-20T19:20:30+01:00') # Time | End of the period, UTC, not included. Needs `from`; default now.
}

begin
  # Tasks, one row each
  result = api_instance.export_llm_usage(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->export_llm_usage: #{e}"
end
```

#### Using the export_llm_usage_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmUsageExport>, Integer, Hash)> export_llm_usage_with_http_info(opts)

```ruby
begin
  # Tasks, one row each
  data, status_code, headers = api_instance.export_llm_usage_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmUsageExport>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->export_llm_usage_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **format** | **String** | &#x60;csv&#x60;: a file, the next cursor in &#x60;X-Next-Cursor&#x60;. | [optional][default to &#39;json&#39;] |
| **cursor** | **String** |  | [optional] |
| **limit** | **Integer** | Tasks per page. | [optional][default to 200] |
| **order** | **String** | &#x60;asc&#x60;: oldest first. &#x60;desc&#x60;: newest first. | [optional][default to &#39;asc&#39;] |
| **status** | [**Array&lt;String&gt;**](String.md) | Only these statuses; &#x60;in_progress&#x60;: queued and running. | [optional] |
| **since** | **String** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **Time** | Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **Time** | End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

[**LlmUsageExport**](LlmUsageExport.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## get_llm_limits

> <LlmLimitsResponse> get_llm_limits

LLM limits and what is in use

The account's limits, and what it has in use now.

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

api_instance = ScrapeBeaver::LLMApi.new

begin
  # LLM limits and what is in use
  result = api_instance.get_llm_limits
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->get_llm_limits: #{e}"
end
```

#### Using the get_llm_limits_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmLimitsResponse>, Integer, Hash)> get_llm_limits_with_http_info

```ruby
begin
  # LLM limits and what is in use
  data, status_code, headers = api_instance.get_llm_limits_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmLimitsResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->get_llm_limits_with_http_info: #{e}"
end
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**LlmLimitsResponse**](LlmLimitsResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## get_llm_task

> <LlmTask> get_llm_task(task_id, opts)

One task, finished or not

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

api_instance = ScrapeBeaver::LLMApi.new
task_id = 'task_id_example' # String | 
opts = {
  wait_seconds: 56 # Integer | 
}

begin
  # One task, finished or not
  result = api_instance.get_llm_task(task_id, opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->get_llm_task: #{e}"
end
```

#### Using the get_llm_task_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmTask>, Integer, Hash)> get_llm_task_with_http_info(task_id, opts)

```ruby
begin
  # One task, finished or not
  data, status_code, headers = api_instance.get_llm_task_with_http_info(task_id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmTask>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->get_llm_task_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **task_id** | **String** |  |  |
| **wait_seconds** | **Integer** |  | [optional][default to 0] |

### Return type

[**LlmTask**](LlmTask.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## get_llm_usage

> <LlmUsageResponse> get_llm_usage(opts)

LLM usage over a period

Tasks created in the period, in total, per engine and per key.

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

api_instance = ScrapeBeaver::LLMApi.new
opts = {
  since: 'since_example', # String | How far back from now: a number and `m`, `h` or `d`, e.g. `90m`, `24h`, `7d`. Default 24h.
  from: Time.parse('2013-10-20T19:20:30+01:00'), # Time | Start of the period, UTC. Instead of `since`.
  to: Time.parse('2013-10-20T19:20:30+01:00') # Time | End of the period, UTC, not included. Needs `from`; default now.
}

begin
  # LLM usage over a period
  result = api_instance.get_llm_usage(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->get_llm_usage: #{e}"
end
```

#### Using the get_llm_usage_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmUsageResponse>, Integer, Hash)> get_llm_usage_with_http_info(opts)

```ruby
begin
  # LLM usage over a period
  data, status_code, headers = api_instance.get_llm_usage_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmUsageResponse>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->get_llm_usage_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **since** | **String** | How far back from now: a number and &#x60;m&#x60;, &#x60;h&#x60; or &#x60;d&#x60;, e.g. &#x60;90m&#x60;, &#x60;24h&#x60;, &#x60;7d&#x60;. Default 24h. | [optional] |
| **from** | **Time** | Start of the period, UTC. Instead of &#x60;since&#x60;. | [optional] |
| **to** | **Time** | End of the period, UTC, not included. Needs &#x60;from&#x60;; default now. | [optional] |

### Return type

[**LlmUsageResponse**](LlmUsageResponse.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## list_llm_engines

> <LlmEngineList> list_llm_engines

Engines available now, with price and typical time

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

api_instance = ScrapeBeaver::LLMApi.new

begin
  # Engines available now, with price and typical time
  result = api_instance.list_llm_engines
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->list_llm_engines: #{e}"
end
```

#### Using the list_llm_engines_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmEngineList>, Integer, Hash)> list_llm_engines_with_http_info

```ruby
begin
  # Engines available now, with price and typical time
  data, status_code, headers = api_instance.list_llm_engines_with_http_info
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmEngineList>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->list_llm_engines_with_http_info: #{e}"
end
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**LlmEngineList**](LlmEngineList.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## list_llm_tasks

> <LlmTaskPage> list_llm_tasks(opts)

Tasks, newest first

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

api_instance = ScrapeBeaver::LLMApi.new
opts = {
  engine: 'engine_example', # String | 
  status: 'status_example', # String | 
  tag: 'tag_example', # String | 
  since: Time.parse('2013-10-20T19:20:30+01:00'), # Time | 
  cursor: 'cursor_example', # String | 
  limit: 56 # Integer | 
}

begin
  # Tasks, newest first
  result = api_instance.list_llm_tasks(opts)
  p result
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->list_llm_tasks: #{e}"
end
```

#### Using the list_llm_tasks_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<LlmTaskPage>, Integer, Hash)> list_llm_tasks_with_http_info(opts)

```ruby
begin
  # Tasks, newest first
  data, status_code, headers = api_instance.list_llm_tasks_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <LlmTaskPage>
rescue ScrapeBeaver::ApiError => e
  puts "Error when calling LLMApi->list_llm_tasks_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **engine** | **String** |  | [optional] |
| **status** | **String** |  | [optional] |
| **tag** | **String** |  | [optional] |
| **since** | **Time** |  | [optional] |
| **cursor** | **String** |  | [optional] |
| **limit** | **Integer** |  | [optional][default to 100] |

### Return type

[**LlmTaskPage**](LlmTaskPage.md)

### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

