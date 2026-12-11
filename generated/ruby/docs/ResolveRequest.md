# ScrapeBeaver::ResolveRequest

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | The search&#39;s &#x60;search_metadata.id&#x60;. |  |
| **links** | **Array&lt;String&gt;** |  | [optional] |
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

