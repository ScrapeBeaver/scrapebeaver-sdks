# ScrapeBeaver::OrganicResult

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **position** | **Integer** |  |  |
| **title** | **String** |  |  |
| **link** | **String** | Where the result leads. Still Google&#39;s /goto wrapper when it could not be resolved. |  |
| **redirect_link** | **String** |  | [optional] |
| **link_status** | **String** | Known values: &#x60;pending&#x60;; new ones may be added. | [optional] |
| **displayed_link** | **String** |  | [optional] |
| **snippet** | **String** |  | [optional] |
| **snippet_highlighted_words** | **Array&lt;String&gt;** |  | [optional] |
| **date** | **String** |  | [optional] |
| **source** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::OrganicResult.new(
  position: null,
  title: null,
  link: null,
  redirect_link: null,
  link_status: null,
  displayed_link: null,
  snippet: null,
  snippet_highlighted_words: null,
  date: null,
  source: null
)
```

