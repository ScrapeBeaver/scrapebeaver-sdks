

# LimitRefused

A `429`: which of the client's limits the request met, and when to send it again.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**detail** | **String** |  |  |
|**limit** | **String** | &#x60;concurrency&#x60;: too many searches in flight. &#x60;rate&#x60;: too many started per minute. &#x60;monthly&#x60;: the plan&#39;s searches this month are used; &#x60;retry_after&#x60; runs to the next month. Known values: &#x60;concurrency&#x60;, &#x60;rate&#x60;, &#x60;monthly&#x60;; new ones may be added. |  |
|**allowed** | **Integer** | The limit&#39;s value: searches in flight, searches started per minute, or searches a month. |  |
|**retryAfter** | **Integer** | Seconds to wait; the same number as the &#x60;Retry-After&#x60; header. |  |



