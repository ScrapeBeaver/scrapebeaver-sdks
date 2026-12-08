

# ResolveRequest

`POST /v1/resolve`: a search's /goto links, resolved once Google lets them through.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **String** | The search&#39;s &#x60;search_metadata.id&#x60;. |  |
|**links** | **List&lt;String&gt;** |  |  [optional] |
|**wait** | **Boolean** | Asked before Google lets the page&#39;s links through (about 150 s after the search): false answers &#x60;pending&#x60; at once, with &#x60;retry_after&#x60;; true holds the call open until then and resolves, so the call may take up to about 160 s. |  [optional] |



