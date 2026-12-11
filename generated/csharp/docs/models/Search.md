# ScrapeBeaver.Model.Search

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Query** | **string** | What was searched for. | 
**Country** | **string** | The country it was searched from. | 
**Tier** | **string** | The tier it was served on, as &#x60;/v1/search/limits&#x60; names it. | 
**RequestedAt** | **DateTime** | When it was received, UTC. | 
**Status** | **string** | &#x60;succeeded&#x60;, &#x60;failed&#x60;, or &#x60;running&#x60; while it is still being served. | 
**Success** | **bool** | Whether it returned a page of results. | 
**Results** | **int** | Organic results it returned. | 
**Attempts** | **int** | Physical attempts it took. | 
**BandwidthBytes** | **int** | Bytes received from Google for it. | 
**Page** | **int** | The results page it asked for, from 1 (&#x60;start&#x60; 0 is page 1, 10 page 2). | 
**RequestId** | **string** |  | 
**Key** | **string** |  | 
**KeyLabel** | **string** |  | 
**Verdict** | **string** |  | 
**DurationMs** | **int** |  | 
**Gl** | **string** |  | 
**Hl** | **string** |  | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

