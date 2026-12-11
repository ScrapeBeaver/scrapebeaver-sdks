# ScrapeBeaver::LlmKeyUsage

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **tasks** | **Integer** | Tasks created in the period. |  |
| **answers** | **Integer** | Completed with an answer. |  |
| **failed** | **Integer** | Failed or expired. |  |
| **cancelled** | **Integer** |  |  |
| **in_progress** | **Integer** | Queued or running. |  |
| **queued** | **Integer** |  |  |
| **running** | **Integer** |  |  |
| **credits** | **Integer** | Credits charged for them. |  |
| **key_id** | **String** |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmKeyUsage.new(
  tasks: null,
  answers: null,
  failed: null,
  cancelled: null,
  in_progress: null,
  queued: null,
  running: null,
  credits: null,
  key_id: null
)
```

