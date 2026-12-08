

# Figures

What was used over a period. A search is one request to a search endpoint (`/v1/search/light`, `/v1/search`), however many attempts it took; a repeated `request_id` and a request refused at the door are not searches.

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



