# ScrapeBeaver::KeyFigures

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
| **prefix** | **String** | The key&#39;s first characters, as &#x60;keys list&#x60; shows them. |  |
| **label** | **String** | The key&#39;s label, given when it was issued. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::KeyFigures.new(
  searches: null,
  succeeded: null,
  failed: null,
  success_rate: null,
  credits: null,
  attempts: null,
  bandwidth_bytes: null,
  prefix: null,
  label: null
)
```

