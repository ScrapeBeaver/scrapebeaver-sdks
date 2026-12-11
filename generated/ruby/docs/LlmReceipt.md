# ScrapeBeaver::LlmReceipt

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **captured_at** | **Time** |  |  |
| **exit_country** | **String** |  |  |
| **exit_type** | **String** | Known values: &#x60;isp&#x60;, &#x60;residential&#x60;, &#x60;mobile&#x60;; new ones may be added. |  |
| **attempts** | **Integer** |  |  |
| **retries** | **Array&lt;String&gt;** |  |  |
| **session_question** | **Integer** |  |  |
| **driver** | **String** |  |  |
| **evidence_sha256** | **String** |  |  |
| **evidence_expires_at** | **Time** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmReceipt.new(
  captured_at: null,
  exit_country: null,
  exit_type: null,
  attempts: null,
  retries: null,
  session_question: null,
  driver: null,
  evidence_sha256: null,
  evidence_expires_at: null
)
```

