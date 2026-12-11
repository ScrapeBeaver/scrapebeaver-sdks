

# LedgerLineResponse

One change of the account's credits: a paid period, a refund, an operator's grant, a charge.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **String** |  |  |
|**kind** | [**KindEnum**](#KindEnum) |  |  |
|**delta** | **Integer** | Change of paid credits. |  |
|**creditsUsed** | **Integer** |  |  |
|**plan** | **String** |  |  |
|**amount** | **String** |  |  |
|**currency** | **String** |  |  |
|**product** | **String** |  |  |
|**sku** | **String** |  |  |
|**ref** | **String** |  |  |
|**createdAt** | **OffsetDateTime** |  |  |



## Enum: KindEnum

| Name | Value |
|---- | -----|
| PLAN_PERIOD | &quot;plan_period&quot; |
| REFUND | &quot;refund&quot; |
| MANUAL | &quot;manual&quot; |
| OPENING | &quot;opening&quot; |
| CAPTURE | &quot;capture&quot; |
| CAPTURE_REVERSED | &quot;capture_reversed&quot; |



