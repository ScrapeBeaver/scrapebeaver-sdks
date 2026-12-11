

# LlmUsageTask


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **String** |  |  |
|**engine** | **String** |  |  |
|**country** | **String** |  |  |
|**tag** | **String** |  |  |
|**keyId** | **String** |  |  |
|**prompt** | **String** |  |  |
|**status** | [**StatusEnum**](#StatusEnum) |  |  |
|**outcome** | **String** |  |  |
|**errorCode** | **String** |  |  |
|**creditsCharged** | **Integer** |  |  |
|**createdAt** | **OffsetDateTime** |  |  |
|**startedAt** | **OffsetDateTime** |  |  |
|**completedAt** | **OffsetDateTime** |  |  |
|**deadlineAt** | **OffsetDateTime** |  |  |
|**attempts** | **Integer** |  |  |
|**queueSeconds** | **BigDecimal** |  |  |
|**runSeconds** | **BigDecimal** |  |  |
|**totalSeconds** | **BigDecimal** |  |  |



## Enum: StatusEnum

| Name | Value |
|---- | -----|
| QUEUED | &quot;queued&quot; |
| RUNNING | &quot;running&quot; |
| COMPLETED | &quot;completed&quot; |
| FAILED | &quot;failed&quot; |
| EXPIRED | &quot;expired&quot; |
| CANCELLED | &quot;cancelled&quot; |



