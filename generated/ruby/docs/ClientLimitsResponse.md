# ScrapeBeaver::ClientLimitsResponse

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **enforced** | **Boolean** | False while the limits are not applied: nothing is refused for them. |  |
| **account** | [**TierLimitsNow**](TierLimitsNow.md) | The account&#39;s limits: every request of the client counts on them together, whichever product and endpoint it is of. |  |
| **tiers** | [**Hash&lt;String, TierLimitsNow&gt;**](TierLimitsNow.md) | &#x60;full&#x60; and &#x60;rendered&#x60;: the caps of &#x60;/v1/search&#x60; and &#x60;/v1/search/rendered&#x60;, which a request of theirs is held to besides the account&#39;s. &#x60;light&#x60; is the account&#39;s own numbers again, for a reader from before the account&#39;s limits were one count. |  |

## Example

```ruby
require 'scrapebeaver'

instance = ScrapeBeaver::ClientLimitsResponse.new(
  enforced: null,
  account: null,
  tiers: null
)
```

