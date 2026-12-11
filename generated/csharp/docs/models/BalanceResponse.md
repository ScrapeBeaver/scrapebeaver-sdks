# ScrapeBeaver.Model.BalanceResponse
Credits now (design §3, new): what is left, what is held, and what can be reserved.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Paid** | **int** | Paid credits left, not counting reserved ones; below zero after a refund. | 
**Reserved** | **int** | Held for work that has not finished. | 
**MonthUsed** | **int** | Credits reserved or spent this UTC month, paid ones included. | 
**MonthRenewsAt** | **DateTime** |  | 
**MonthlyAllowance** | **int** |  | 
**Available** | **int** |  | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

