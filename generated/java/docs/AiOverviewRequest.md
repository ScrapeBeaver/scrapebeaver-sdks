

# AiOverviewRequest

What `/v1/search/ai-overview` takes: a query, and where it is asked from.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**query** | **String** | What to ask Google. |  |
|**country** | **String** |  |  [optional] |
|**locale** | **String** | The page&#39;s language (&#x60;hl&#x60;). Google writes overviews in some languages and countries only. |  [optional] |
|**uule** | **String** | Ask as if from this place: a Google UULE, as on &#x60;/v1/search/light&#x60;. |  [optional] |
|**maxAttempts** | **Integer** |  |  [optional] |
|**requestId** | **String** | Your id for this request. Sent again for the same request it is answered from what is stored; sent again for a different one, or after another endpoint answered it, it is refused with 409. |  [optional] |



