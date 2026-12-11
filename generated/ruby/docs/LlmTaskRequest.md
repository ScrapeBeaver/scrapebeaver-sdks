# ScrapeBeaver::LlmTaskRequest

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **prompt** | **String** |  |  |
| **tag** | **String** |  | [optional] |
| **wait_seconds** | **Integer** |  | [optional][default to 0] |
| **deadline_seconds** | **Integer** |  | [optional][default to 86400] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::LlmTaskRequest.new(
  prompt: null,
  tag: null,
  wait_seconds: null,
  deadline_seconds: null
)
```

