# ScrapeBeaver::LlmTask

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  |  |
| **engine** | **String** |  |  |
| **country** | **String** |  |  |
| **prompt** | **String** |  |  |
| **tag** | **String** |  |  |
| **status** | **String** | Known values: &#x60;queued&#x60;, &#x60;running&#x60;, &#x60;completed&#x60;, &#x60;failed&#x60;, &#x60;expired&#x60;, &#x60;cancelled&#x60;; new ones may be added. |  |
| **outcome** | **String** | Known values: &#x60;answer&#x60;, &#x60;refused&#x60;, &#x60;empty&#x60;, &#x60;blocked&#x60;, &#x60;unavailable&#x60;, &#x60;timeout&#x60;, &#x60;error&#x60;; new ones may be added. |  |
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

