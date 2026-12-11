# # BalanceResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**paid** | **int** | Paid credits left, not counting reserved ones; below zero after a refund. |
**reserved** | **int** | Held for work that has not finished. |
**monthly_allowance** | **int** |  |
**month_used** | **int** | Credits reserved or spent this UTC month, paid ones included. |
**available** | **int** |  |
**month_renews_at** | **\DateTime** |  |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
