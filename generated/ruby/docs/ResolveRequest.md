# ScrapeBeaver::ResolveRequest

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | The search&#39;s &#x60;search_metadata.id&#x60;. |  |
| **links** | **Array&lt;String&gt;** | At most 50 of the search&#39;s &#x60;/goto&#x60; links, each exactly as the search returned it in &#x60;link&#x60;. Without it, every link of the search that came as a &#x60;/goto&#x60;, up to 50, in the search&#39;s order. | [optional] |
| **wait** | **Boolean** | False (the default): the call answers at once, with the links found so far, and the rest resolve in the background; read them with &#x60;GET /v1/resolve/{id}&#x60; after &#x60;retry_after&#x60;. True: the call is held until they are resolved, for 40 s at most, and then answers what is there. | [optional][default to false] |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ResolveRequest.new(
  id: null,
  links: null,
  wait: null
)
```

