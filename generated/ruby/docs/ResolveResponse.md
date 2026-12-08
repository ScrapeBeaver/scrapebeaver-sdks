# ScrapeBeaver::ResolveResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | The search&#39;s id. |  |
| **status** | **String** | &#x60;complete&#x60;: every link has its address, or none to find. &#x60;partial&#x60;: some ran out of time; call again after &#x60;retry_after&#x60; and only those are asked. &#x60;pending&#x60;: Google does not let the search&#39;s links through yet; nothing was asked, call again after &#x60;retry_after&#x60;. |  |
| **retry_after** | **Integer** |  | [optional] |
| **links** | [**Array&lt;ResolvedLink&gt;**](ResolvedLink.md) |  |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ResolveResponse.new(
  id: null,
  status: null,
  retry_after: null,
  links: null
)
```

