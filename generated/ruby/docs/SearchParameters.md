# ScrapeBeaver::SearchParameters

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **engine** | **String** |  |  |
| **q** | **String** |  |  |
| **gl** | **String** |  | [optional] |
| **hl** | **String** |  | [optional] |
| **device** | **String** |  | [optional] |
| **safe** | **String** |  | [optional] |
| **time_range** | **String** |  | [optional] |
| **uule** | **String** |  | [optional] |
| **start** | **Integer** | The offset the page was asked for: 0 is the first page. | [optional][default to 0] |
| **url** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::SearchParameters.new(
  engine: null,
  q: null,
  gl: null,
  hl: null,
  device: null,
  safe: null,
  time_range: null,
  uule: null,
  start: null,
  url: null
)
```

