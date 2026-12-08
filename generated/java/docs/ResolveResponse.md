

# ResolveResponse


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **String** | The search&#39;s id. |  |
|**status** | [**StatusEnum**](#StatusEnum) | &#x60;complete&#x60;: every link has its address, or none to find. &#x60;partial&#x60;: some ran out of time; call again after &#x60;retry_after&#x60; and only those are asked. &#x60;pending&#x60;: Google does not let the search&#39;s links through yet; nothing was asked, call again after &#x60;retry_after&#x60;. |  |
|**retryAfter** | **Integer** |  |  [optional] |
|**links** | [**List&lt;ResolvedLink&gt;**](ResolvedLink.md) |  |  |



## Enum: StatusEnum

| Name | Value |
|---- | -----|
| COMPLETE | &quot;complete&quot; |
| PARTIAL | &quot;partial&quot; |
| PENDING | &quot;pending&quot; |



