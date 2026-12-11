# ScrapeBeaver::LlmUsageTask

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  |  |
| **engine** | **String** |  |  |
| **country** | **String** |  |  |
| **tag** | **String** |  |  |
| **key_id** | **String** |  |  |
| **prompt** | **String** |  |  |
| **status** | **String** | Known values: &#x60;queued&#x60;, &#x60;running&#x60;, &#x60;completed&#x60;, &#x60;failed&#x60;, &#x60;expired&#x60;, &#x60;cancelled&#x60;; new ones may be added. |  |
| **outcome** | **String** |  |  |
| **error_code** | **String** |  |  |
| **credits_charged** | **Integer** |  |  |
| **created_at** | **Time** |  |  |
| **started_at** | **Time** |  |  |
| **completed_at** | **Time** |  |  |
| **deadline_at** | **Time** |  |  |
| **attempts** | **Integer** |  |  |
| **queue_seconds** | **Float** |  |  |
| **run_seconds** | **Float** |  |  |
| **total_seconds** | **Float** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmUsageTask.new(
  id: null,
  engine: null,
  country: null,
  tag: null,
  key_id: null,
  prompt: null,
  status: null,
  outcome: null,
  error_code: null,
  credits_charged: null,
  created_at: null,
  started_at: null,
  completed_at: null,
  deadline_at: null,
  attempts: null,
  queue_seconds: null,
  run_seconds: null,
  total_seconds: null
)
```

