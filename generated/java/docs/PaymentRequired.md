

# PaymentRequired

A `402`: the account's credits are used. Nothing was searched; it does not come back by waiting.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**detail** | **String** |  |  |
|**limit** | [**LimitEnum**](#LimitEnum) | &#x60;credits&#x60;: the paid plan&#39;s credits are used. |  |
|**balance** | **Integer** | Credits left: 0, or a few below it when searches that started together all ran. |  |



## Enum: LimitEnum

| Name | Value |
|---- | -----|
| CREDITS | &quot;credits&quot; |



