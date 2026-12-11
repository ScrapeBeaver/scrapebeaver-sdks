

# BalanceResponse

Credits now (design §3, new): what is left, what is held, and what can be reserved.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**paid** | **Integer** | Paid credits left, not counting reserved ones; below zero after a refund. |  |
|**reserved** | **Integer** | Held for work that has not finished. |  |
|**monthlyAllowance** | **Integer** |  |  |
|**monthUsed** | **Integer** | Credits reserved or spent this UTC month, paid ones included. |  |
|**available** | **Integer** |  |  |
|**monthRenewsAt** | **OffsetDateTime** |  |  |



