

# KeyFigures


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**searches** | **Integer** | Searches made. |  |
|**succeeded** | **Integer** | Searches that returned a page of results. |  |
|**failed** | **Integer** | Searches that returned no results: CAPTCHA, no profile, timeout. |  |
|**successRate** | **BigDecimal** |  |  |
|**credits** | **Integer** | Credits those searches cost: each one that succeeded, its endpoint&#39;s number. |  [optional] |
|**attempts** | **Integer** | Physical attempts behind those searches, retries included. |  |
|**bandwidthBytes** | **Integer** | Bytes received from Google for them. |  |
|**prefix** | **String** | The key&#39;s first characters, as &#x60;keys list&#x60; shows them. |  |
|**label** | **String** | The key&#39;s label, given when it was issued. |  |



