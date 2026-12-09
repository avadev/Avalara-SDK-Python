# Avalara.SDK.PriceEstimatesApi

All URIs are relative to *https://trade.api.sbx.avalara.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**predict_price**](PriceEstimatesApi.md#predict_price) | **POST** /api/v1/trade/price-predictions | Estimate a market price range for a product


# **predict_price**
> PricePredictionResponse predict_price(price_prediction_request)

Estimate a market price range for a product

Estimates a typical market price range for a product from its description. This is a market estimate, not a transaction value: never use it as a declared value.  The predictor estimates in its own currency (US dollars today), and the figures are converted to the `currency` you request at the current exchange rate, so `priceRange` is in that currency. A request in the predictor's own currency, `USD` by default, needs no conversion. If the exchange rate cannot be obtained the request fails with `503 sourceUnavailable`; the response never carries figures in one currency under another currency's label. 

### Example

* Basic Authentication (licenseKey):
* Bearer (JWT) Authentication (bearerAuth):

```python
import time
import Avalara.SDK
from Avalara.SDK.api.CrossBorder.V1 import price_estimates_api
PricePredictionRequest
Problem
PricePredictionResponse
from pprint import pprint
    
# Define configuration object with parameters specified to your application.
configuration = Avalara.SDK.Configuration(
    app_name='test app'
    app_version='1.0'
    machine_name='some machine'
    client_id='<Your Avalara Identity Client Id>'
    client_secret='<Your Avalara Identity Client Secret>'
    environment='sandbox'
)
# Enter a context with an instance of the API client
with Avalara.SDK.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = price_estimates_api.PriceEstimatesApi(api_client)
    price_prediction_request = Avalara.SDK.PricePredictionRequest() # PricePredictionRequest | 
    x_correlation_id = '6b1f2e40-9c3a-4d55-8a21-0f7c9b2d1e88' # str | Optional client-supplied identifier used to trace a single logical operation across systems.  When supplied, the value is propagated unchanged to every Avalara service involved in servicing the call and returned unchanged in the `X-Correlation-ID` response header. When omitted, the server generates one and propagates that instead — so a correlation id is always present and always returned.  Opaque to the server: it does not affect routing, caching, or the computed result, and it carries no idempotency guarantee. Reusing a value across unrelated calls is permitted but makes tracing ambiguous. A UUID is recommended.  (optional)
    x_avalara_client = 'AcmeCommerce; 3.2.0; AvalaraNetClient; 24.1.0; ACME-WEB-01' # str | Optional caller identification, used for support diagnostics and usage analytics.  Convention is `AppName; AppVersion; Adapter; AdapterVersion; MachineName` — any component may be omitted. Purely informational: it does not affect authentication, routing, or the computed result.  (optional)
    # example passing only required values which don't have defaults set
    try:
        # Estimate a market price range for a product
        api_response = api_instance.predict_price(price_prediction_request)
        pprint(api_response)
    except Avalara.SDK.ApiException as e:
        print("Exception when calling PriceEstimatesApi->predict_price: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Estimate a market price range for a product
        api_response = api_instance.predict_price(price_prediction_request, x_correlation_id=x_correlation_id, x_avalara_client=x_avalara_client)
        pprint(api_response)
    except Avalara.SDK.ApiException as e:
        print("Exception when calling PriceEstimatesApi->predict_price: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **price_prediction_request** | [**PricePredictionRequest**](PricePredictionRequest.md)|  |
 **x_correlation_id** | **str**| Optional client-supplied identifier used to trace a single logical operation across systems.  When supplied, the value is propagated unchanged to every Avalara service involved in servicing the call and returned unchanged in the &#x60;X-Correlation-ID&#x60; response header. When omitted, the server generates one and propagates that instead — so a correlation id is always present and always returned.  Opaque to the server: it does not affect routing, caching, or the computed result, and it carries no idempotency guarantee. Reusing a value across unrelated calls is permitted but makes tracing ambiguous. A UUID is recommended.  | [optional]
 **x_avalara_client** | **str**| Optional caller identification, used for support diagnostics and usage analytics.  Convention is &#x60;AppName; AppVersion; Adapter; AdapterVersion; MachineName&#x60; — any component may be omitted. Purely informational: it does not affect authentication, routing, or the computed result.  | [optional]

### Return type

[**PricePredictionResponse**](PricePredictionResponse.md)

### Authorization

[licenseKey](../README.md#licenseKey), [bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json


### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success. |  * X-Correlation-ID -  <br>  |
**400** |  |  -  |
**401** |  |  -  |
**403** |  |  -  |
**405** |  |  -  |
**406** |  |  -  |
**415** |  |  -  |
**422** |  |  -  |
**429** |  |  -  |
**500** |  |  -  |
**503** |  |  -  |

[[Back to top]](#) [[Back to API list]](../../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../../README.md#documentation-for-models) [[Back to README]](../../../README.md)

