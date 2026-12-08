# ScrapeBeaver::Figures

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **searches** | **Integer** | Searches made. |  |
| **succeeded** | **Integer** | Searches that returned a page of results. |  |
| **failed** | **Integer** | Searches that returned no results: CAPTCHA, no profile, timeout. |  |
| **success_rate** | **Float** |  |  |
| **credits** | **Integer** | Credits those searches cost: each one that succeeded, its endpoint&#39;s number. | [optional][default to 0] |
| **attempts** | **Integer** | Physical attempts behind those searches, retries included. |  |
| **bandwidth_bytes** | **Integer** | Bytes received from Google for them. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::Figures.new(
  searches: null,
  succeeded: null,
  failed: null,
  success_rate: null,
  credits: null,
  attempts: null,
  bandwidth_bytes: null
)
```

