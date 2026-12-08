# ScrapeBeaver::NewsPagination

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **current** | **Integer** | The page this is, from 1. |  |
| **next_start** | **Integer** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::NewsPagination.new(
  current: null,
  next_start: null
)
```

