# ScrapeBeaver::Pagination

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **current** | **Integer** | The page number, from 1. |  |
| **next_start** | **Integer** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::Pagination.new(
  current: null,
  next_start: null
)
```

