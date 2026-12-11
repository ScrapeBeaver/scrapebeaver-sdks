# ScrapeBeaver::LlmTask

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  |  |
| **engine** | **String** |  |  |
| **country** | **String** |  |  |
| **prompt** | **String** |  |  |
| **tag** | **String** |  |  |
| **status** | **String** |  |  |
| **outcome** | **String** |  |  |
| **created_at** | **Time** |  |  |
| **completed_at** | **Time** |  |  |
| **answer** | [**LlmAnswer**](LlmAnswer.md) |  |  |
| **sources** | [**Array&lt;LlmSource&gt;**](LlmSource.md) |  |  |
| **credits_charged** | **Integer** |  |  |
| **receipt** | [**LlmReceipt**](LlmReceipt.md) |  |  |
| **error** | [**LlmTaskError**](LlmTaskError.md) |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmTask.new(
  id: null,
  engine: null,
  country: null,
  prompt: null,
  tag: null,
  status: null,
  outcome: null,
  created_at: null,
  completed_at: null,
  answer: null,
  sources: null,
  credits_charged: null,
  receipt: null,
  error: null
)
```

