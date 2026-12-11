

# LedgerLineResponse

One change of the account's credits: a paid period, a refund, an operator's grant, a charge.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **String** |  |  |
|**kind** | **String** | Known values: &#x60;plan_period&#x60;, &#x60;refund&#x60;, &#x60;manual&#x60;, &#x60;opening&#x60;, &#x60;capture&#x60;, &#x60;capture_reversed&#x60;; new ones may be added. |  |
|**delta** | **Integer** | Change of paid credits. |  |
|**creditsUsed** | **Integer** |  |  |
|**plan** | **String** |  |  |
|**amount** | **String** |  |  |
|**currency** | **String** |  |  |
|**product** | **String** |  |  |
|**sku** | **String** |  |  |
|**ref** | **String** |  |  |
|**createdAt** | **OffsetDateTime** |  |  |



