# # Search

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **string** |  |
**query** | **string** | What was searched for. |
**country** | **string** | The country it was searched from. |
**key** | **string** |  |
**key_label** | **string** |  |
**tier** | **string** | The tier it was served on, as &#x60;/v1/search/limits&#x60; names it. |
**requested_at** | **\DateTime** | When it was received, UTC. |
**status** | **string** | &#x60;succeeded&#x60;, &#x60;failed&#x60;, or &#x60;running&#x60; while it is still being served. |
**success** | **bool** | Whether it returned a page of results. |
**results** | **int** | Organic results it returned. |
**verdict** | **string** |  |
**attempts** | **int** | Physical attempts it took. |
**duration_ms** | **int** |  |
**bandwidth_bytes** | **int** | Bytes received from Google for it. |
**page** | **int** | The results page it asked for, from 1 (&#x60;start&#x60; 0 is page 1, 10 page 2). |
**gl** | **string** |  |
**hl** | **string** |  |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
