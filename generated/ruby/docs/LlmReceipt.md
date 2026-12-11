# ScrapeBeaver::LlmReceipt

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **captured_at** | **Time** |  |  |
| **exit_country** | **String** |  |  |
| **exit_type** | **String** |  |  |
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

