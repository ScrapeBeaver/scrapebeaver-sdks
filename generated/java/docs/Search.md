

# Search


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**requestId** | **String** |  |  |
|**query** | **String** | What was searched for. |  |
|**country** | **String** | The country it was searched from. |  |
|**key** | **String** |  |  |
|**keyLabel** | **String** |  |  |
|**tier** | **String** | The tier it was served on, as &#x60;/v1/search/limits&#x60; names it. |  |
|**requestedAt** | **OffsetDateTime** | When it was received, UTC. |  |
|**status** | **String** | &#x60;succeeded&#x60;, &#x60;failed&#x60;, or &#x60;running&#x60; while it is still being served. |  |
|**success** | **Boolean** | Whether it returned a page of results. |  |
|**results** | **Integer** | Organic results it returned. |  |
|**verdict** | **String** |  |  |
|**attempts** | **Integer** | Physical attempts it took. |  |
|**durationMs** | **Integer** |  |  |
|**bandwidthBytes** | **Integer** | Bytes received from Google for it. |  |
|**page** | **Integer** | The results page it asked for, from 1 (&#x60;start&#x60; 0 is page 1, 10 page 2). |  |
|**gl** | **String** |  |  |
|**hl** | **String** |  |  |



