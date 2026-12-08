# ScrapeBeaver::NewsResult

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **position** | **Integer** | The article&#39;s place on the page, from 1. |  |
| **title** | **String** |  |  |
| **link** | **String** | Where the article is. Google gives a link of its own that leads there; it is followed for you, and where that could not be done in time this is Google&#39;s link, with no &#x60;redirect_link&#x60;. |  |
| **redirect_link** | **String** |  | [optional] |
| **source** | **String** |  | [optional] |
| **date** | **String** |  | [optional] |
| **published_at** | **Time** |  | [optional] |
| **snippet** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::NewsResult.new(
  position: null,
  title: null,
  link: null,
  redirect_link: null,
  source: null,
  date: null,
  published_at: null,
  snippet: null
)
```

