

# LlmTask


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **String** |  |  |
|**engine** | **String** |  |  |
|**country** | **String** |  |  |
|**prompt** | **String** |  |  |
|**tag** | **String** |  |  |
|**status** | [**StatusEnum**](#StatusEnum) |  |  |
|**outcome** | [**OutcomeEnum**](#OutcomeEnum) |  |  |
|**createdAt** | **OffsetDateTime** |  |  |
|**completedAt** | **OffsetDateTime** |  |  |
|**answer** | [**LlmAnswer**](LlmAnswer.md) |  |  |
|**sources** | [**List&lt;LlmSource&gt;**](LlmSource.md) |  |  |
|**creditsCharged** | **Integer** |  |  |
|**receipt** | [**LlmReceipt**](LlmReceipt.md) |  |  |
|**error** | [**LlmTaskError**](LlmTaskError.md) |  |  |



## Enum: StatusEnum

| Name | Value |
|---- | -----|
| QUEUED | &quot;queued&quot; |
| RUNNING | &quot;running&quot; |
| COMPLETED | &quot;completed&quot; |
| FAILED | &quot;failed&quot; |
| EXPIRED | &quot;expired&quot; |
| CANCELLED | &quot;cancelled&quot; |



## Enum: OutcomeEnum

| Name | Value |
|---- | -----|
| ANSWER | &quot;answer&quot; |
| REFUSED | &quot;refused&quot; |
| EMPTY | &quot;empty&quot; |
| BLOCKED | &quot;blocked&quot; |
| UNAVAILABLE | &quot;unavailable&quot; |
| TIMEOUT | &quot;timeout&quot; |
| ERROR | &quot;error&quot; |



