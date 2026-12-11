

# LlmReceipt


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**capturedAt** | **OffsetDateTime** |  |  |
|**exitCountry** | **String** |  |  |
|**exitType** | [**ExitTypeEnum**](#ExitTypeEnum) |  |  |
|**attempts** | **Integer** |  |  |
|**retries** | [**List&lt;RetriesEnum&gt;**](#List&lt;RetriesEnum&gt;) |  |  |
|**sessionQuestion** | **Integer** |  |  |
|**driver** | **String** |  |  |
|**evidenceSha256** | **String** |  |  |
|**evidenceExpiresAt** | **OffsetDateTime** |  |  |



## Enum: ExitTypeEnum

| Name | Value |
|---- | -----|
| ISP | &quot;isp&quot; |
| RESIDENTIAL | &quot;residential&quot; |
| MOBILE | &quot;mobile&quot; |



## Enum: List&lt;RetriesEnum&gt;

| Name | Value |
|---- | -----|
| IN_CHAT | &quot;in_chat&quot; |
| NEW_SESSION | &quot;new_session&quot; |



