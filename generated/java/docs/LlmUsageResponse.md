

# LlmUsageResponse


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**tasks** | **Integer** | Tasks created in the period. |  |
|**answers** | **Integer** | Completed with an answer. |  |
|**failed** | **Integer** | Failed or expired. |  |
|**cancelled** | **Integer** |  |  |
|**inProgress** | **Integer** | Queued or running. |  |
|**queued** | **Integer** |  |  |
|**running** | **Integer** |  |  |
|**credits** | **Integer** | Credits charged for them. |  |
|**period** | [**LlmUsagePeriod**](LlmUsagePeriod.md) |  |  |
|**successRate** | **BigDecimal** |  |  |
|**timing** | [**LlmTiming**](LlmTiming.md) |  |  |
|**engines** | [**List&lt;LlmEngineUsage&gt;**](LlmEngineUsage.md) |  |  |
|**keys** | [**List&lt;LlmKeyUsage&gt;**](LlmKeyUsage.md) |  |  |



