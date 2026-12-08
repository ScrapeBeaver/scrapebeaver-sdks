# ScrapeBeaver::ImagesParameters

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **engine** | **String** |  | [optional][default to &#39;google_images&#39;] |
| **q** | **String** |  |  |
| **gl** | **String** |  | [optional] |
| **hl** | **String** |  | [optional] |
| **time_range** | **String** |  | [optional] |
| **safe** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ImagesParameters.new(
  engine: null,
  q: null,
  gl: null,
  hl: null,
  time_range: null,
  safe: null
)
```

