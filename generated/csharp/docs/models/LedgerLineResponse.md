# ScrapeBeaver.Model.LedgerLineResponse
One change of the account's credits: a paid period, a refund, an operator's grant, a charge.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **string** |  | 
**Kind** | **string** | Known values: &#x60;plan_period&#x60;, &#x60;refund&#x60;, &#x60;manual&#x60;, &#x60;opening&#x60;, &#x60;capture&#x60;, &#x60;capture_reversed&#x60;; new ones may be added. | 
**Delta** | **int** | Change of paid credits. | 
**CreatedAt** | **DateTime** |  | 
**CreditsUsed** | **int** |  | 
**Plan** | **string** |  | 
**Amount** | **string** |  | 
**Currency** | **string** |  | 
**Product** | **string** |  | 
**Sku** | **string** |  | 
**Ref** | **string** |  | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

