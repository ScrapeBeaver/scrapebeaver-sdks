# # ClientLimitsResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enforced** | **bool** | False while the limits are not applied: nothing is refused for them. |
**account** | [**\ScrapeBeaver\Model\TierLimitsNow**](TierLimitsNow.md) | The account&#39;s limits: every request of the client counts on them together, whichever product and endpoint it is of. |
**tiers** | [**array<string,\ScrapeBeaver\Model\TierLimitsNow>**](TierLimitsNow.md) | &#x60;full&#x60; and &#x60;rendered&#x60;: the caps of &#x60;/v1/search&#x60; and &#x60;/v1/search/rendered&#x60;, which a request of theirs is held to besides the account&#39;s. &#x60;light&#x60; is the account&#39;s own numbers again, for a reader from before the account&#39;s limits were one count. |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
