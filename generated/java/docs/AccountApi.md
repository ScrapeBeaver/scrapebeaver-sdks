# AccountApi

All URIs are relative to *https://api.scrapebeaver.com*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getBalance**](AccountApi.md#getBalance) | **GET** /v1/account/balance | Credits available |
| [**getBalanceWithHttpInfo**](AccountApi.md#getBalanceWithHttpInfo) | **GET** /v1/account/balance | Credits available |
| [**getLedger**](AccountApi.md#getLedger) | **GET** /v1/account/ledger | Credit history |
| [**getLedgerWithHttpInfo**](AccountApi.md#getLedgerWithHttpInfo) | **GET** /v1/account/ledger | Credit history |



## getBalance

> BalanceResponse getBalance()

Credits available

Paid credits left, credits held for running work, the month&#39;s allowance and use, what fits now.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        AccountApi apiInstance = new AccountApi(defaultClient);
        try {
            BalanceResponse result = apiInstance.getBalance();
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getBalance");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**BalanceResponse**](BalanceResponse.md)


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |

## getBalanceWithHttpInfo

> ApiResponse<BalanceResponse> getBalance getBalanceWithHttpInfo()

Credits available

Paid credits left, credits held for running work, the month&#39;s allowance and use, what fits now.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        AccountApi apiInstance = new AccountApi(defaultClient);
        try {
            ApiResponse<BalanceResponse> response = apiInstance.getBalanceWithHttpInfo();
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getBalance");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

ApiResponse<[**BalanceResponse**](BalanceResponse.md)>


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |


## getLedger

> LedgerResponse getLedger(product, since, cursor, limit)

Credit history

The account&#39;s credit history, newest first: paid periods, refunds, operators&#39; grants, charges.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        AccountApi apiInstance = new AccountApi(defaultClient);
        String product = "product_example"; // String | 
        OffsetDateTime since = OffsetDateTime.now(); // OffsetDateTime | 
        String cursor = "cursor_example"; // String | 
        Integer limit = 100; // Integer | 
        try {
            LedgerResponse result = apiInstance.getLedger(product, since, cursor, limit);
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getLedger");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **product** | **String**|  | [optional] |
| **since** | **OffsetDateTime**|  | [optional] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**|  | [optional] [default to 100] |

### Return type

[**LedgerResponse**](LedgerResponse.md)


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

## getLedgerWithHttpInfo

> ApiResponse<LedgerResponse> getLedger getLedgerWithHttpInfo(product, since, cursor, limit)

Credit history

The account&#39;s credit history, newest first: paid periods, refunds, operators&#39; grants, charges.

### Example

```java
// Import classes:
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.ApiException;
import com.scrapebeaver.ApiResponse;
import com.scrapebeaver.Configuration;
import com.scrapebeaver.auth.*;
import com.scrapebeaver.models.*;
import com.scrapebeaver.api.AccountApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.scrapebeaver.com");
        
        // Configure API key authorization: ApiKey
        ApiKeyAuth ApiKey = (ApiKeyAuth) defaultClient.getAuthentication("ApiKey");
        ApiKey.setApiKey("YOUR API KEY");
        // Uncomment the following line to set a prefix for the API key, e.g. "Token" (defaults to null)
        //ApiKey.setApiKeyPrefix("Token");

        // Configure HTTP bearer authorization: BearerKey
        HttpBearerAuth BearerKey = (HttpBearerAuth) defaultClient.getAuthentication("BearerKey");
        BearerKey.setBearerToken("BEARER TOKEN");

        AccountApi apiInstance = new AccountApi(defaultClient);
        String product = "product_example"; // String | 
        OffsetDateTime since = OffsetDateTime.now(); // OffsetDateTime | 
        String cursor = "cursor_example"; // String | 
        Integer limit = 100; // Integer | 
        try {
            ApiResponse<LedgerResponse> response = apiInstance.getLedgerWithHttpInfo(product, since, cursor, limit);
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling AccountApi#getLedger");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **product** | **String**|  | [optional] |
| **since** | **OffsetDateTime**|  | [optional] |
| **cursor** | **String**|  | [optional] |
| **limit** | **Integer**|  | [optional] [default to 100] |

### Return type

ApiResponse<[**LedgerResponse**](LedgerResponse.md)>


### Authorization

[ApiKey](../README.md#ApiKey), [BearerKey](../README.md#BearerKey)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Successful Response |  -  |
| **422** | Validation Error |  -  |

