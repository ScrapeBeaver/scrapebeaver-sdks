# ScrapeBeaver::AiSourceResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **title** | **String** | The source page&#39;s title, as Google&#39;s source card shows it. |  |
| **link** | **String** | Where the card leads, resolved like a result&#39;s &#x60;link&#x60;. |  |
| **redirect_link** | **String** |  | [optional] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::AiSourceResponse.new(
  title: null,
  link: null,
  redirect_link: null
)
```

