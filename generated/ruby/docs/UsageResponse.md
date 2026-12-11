# ScrapeBeaver::UsageResponse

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
| **period** | **Object** | The period the figures cover, as it was resolved. A day older than the journal is kept as one total: it counts whole in the period that holds its 00:00 UTC, so a period with its edges at midnight is exact. |  |
| **products** | [**Array&lt;ProductFigures&gt;**](ProductFigures.md) | Requests, successes and credits per product, for the days the journal still holds: an older day is kept per tier only. | [optional] |
| **tiers** | [**Hash&lt;String, Figures&gt;**](Figures.md) | The same figures per tier, as &#x60;/v1/search/limits&#x60; names the tiers. |  |
| **keys** | [**Array&lt;KeyFigures&gt;**](KeyFigures.md) | The same figures per key of the client; an idle key has zeros. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::UsageResponse.new(
  searches: null,
  succeeded: null,
  failed: null,
  success_rate: null,
  credits: null,
  attempts: null,
  bandwidth_bytes: null,
  period: null,
  products: null,
  tiers: null,
  keys: null
)
```

