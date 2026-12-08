# ScrapeBeaver::VideosParameters

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **engine** | **String** |  | [optional][default to &#39;google_videos&#39;] |
| **q** | **String** |  |  |
| **gl** | **String** |  | [optional] |
| **hl** | **String** |  | [optional] |
| **time_range** | **String** |  | [optional] |
| **safe** | **String** |  | [optional] |
| **start** | **Integer** | The offset the page was asked for: 0 is the first page. | [optional][default to 0] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::VideosParameters.new(
  engine: null,
  q: null,
  gl: null,
  hl: null,
  time_range: null,
  safe: null,
  start: null
)
```

