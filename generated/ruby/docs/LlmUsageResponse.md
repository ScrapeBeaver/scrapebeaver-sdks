# ScrapeBeaver::LlmUsageResponse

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
| **period** | [**LlmUsagePeriod**](LlmUsagePeriod.md) |  |  |
| **success_rate** | **Float** |  |  |
| **timing** | [**LlmTiming**](LlmTiming.md) |  |  |
| **engines** | [**Array&lt;LlmEngineUsage&gt;**](LlmEngineUsage.md) |  |  |
| **keys** | [**Array&lt;LlmKeyUsage&gt;**](LlmKeyUsage.md) |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmUsageResponse.new(
  tasks: null,
  answers: null,
  failed: null,
  cancelled: null,
  in_progress: null,
  queued: null,
  running: null,
  credits: null,
  period: null,
  success_rate: null,
  timing: null,
  engines: null,
  keys: null
)
```

