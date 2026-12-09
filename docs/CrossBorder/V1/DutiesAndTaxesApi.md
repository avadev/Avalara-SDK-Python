# Avalara.SDK.DutiesAndTaxesApi

All URIs are relative to *https://trade.api.sbx.avalara.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**calculate_landed_cost**](DutiesAndTaxesApi.md#calculate_landed_cost) | **POST** /api/v1/trade/calculations | Calculate duty, tax, and fees


# **calculate_landed_cost**
> CalculationResponse calculate_landed_cost(calculation_request)

Calculate duty, tax, and fees

Calculates the import duty, tax, and fees for a shipment, so you can show or collect the landed cost before the goods ship. Charges are returned per line and, for charges assessed once per shipment, at the shipment level.  **Note:** `countryOfOrigin` (COO) is optional on each item, but for the most accurate tariff calculation, provide it. The duty rate, preferential (FTA) eligibility, and antidumping exposure are all resolved against it; a line without it is priced with none of those origin-specific rates.  ## Gifts  Set `natureType` to `31` when the shipment is a gift: goods sent without payment. The destination's gift relief then decides the result, from the shipment's total goods value (`unitValue × quantity` over all items; shipping, handling, and insurance excluded) and each line's HS code.  | Gift | Result | |---|---| | Within the destination's gift limit | Duty and tax components are returned with `amount` `0.00`. Fees are still charged. | | Above the limit | Depends on the destination: duty relieved on some items, duty waived but tax charged, only the value above the limit charged, or the standard calculation. | | Contains goods the destination excludes from gift relief, such as alcohol or tobacco | No relief: the standard calculation. | | Destination without gift relief | The standard calculation. |  `additionalInfo` in the response gives the reason as a code, a colon, and a sentence, for example `GIFT_EXEMPT_US: No duties or taxes calculated because the gift is within the US limit of 100 USD.` Read the code; the sentence is display text.  A gift to `US` is quoted duty only, with no state sales tax; `destinationRegion` is still required. Any other `natureType`, or none, gives the standard calculation and no `additionalInfo`. Declare a shipment the recipient paid for as a sale (for example `11`), never as a gift. 

### Example

* Basic Authentication (licenseKey):
* Bearer (JWT) Authentication (bearerAuth):

```python
import time
import Avalara.SDK
from Avalara.SDK.api.CrossBorder.V1 import duties_and_taxes_api
CalculationRequest
CalculationResponse
Problem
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
    api_instance = duties_and_taxes_api.DutiesAndTaxesApi(api_client)
    calculation_request = {"destinationCountry":"GB","shipFrom":"CN","currency":"USD","shippingCost":"6.00","handlingCost":"2.00","insuranceCost":"1.50","items":[{"hsCode":"610442","quantity":2,"unitValue":"20.00","countryOfOrigin":"CN","commodity":{"title":"Cotton dress","description":"Women's sleeveless knee-length dress, 95% cotton, knitted jersey"}}]} # CalculationRequest | 
    x_correlation_id = '6b1f2e40-9c3a-4d55-8a21-0f7c9b2d1e88' # str | Optional client-supplied identifier used to trace a single logical operation across systems.  When supplied, the value is propagated unchanged to every Avalara service involved in servicing the call and returned unchanged in the `X-Correlation-ID` response header. When omitted, the server generates one and propagates that instead — so a correlation id is always present and always returned.  Opaque to the server: it does not affect routing, caching, or the computed result, and it carries no idempotency guarantee. Reusing a value across unrelated calls is permitted but makes tracing ambiguous. A UUID is recommended.  (optional)
    x_avalara_client = 'AcmeCommerce; 3.2.0; AvalaraNetClient; 24.1.0; ACME-WEB-01' # str | Optional caller identification, used for support diagnostics and usage analytics.  Convention is `AppName; AppVersion; Adapter; AdapterVersion; MachineName` — any component may be omitted. Purely informational: it does not affect authentication, routing, or the computed result.  (optional)
    # example passing only required values which don't have defaults set
    try:
        # Calculate duty, tax, and fees
        api_response = api_instance.calculate_landed_cost(calculation_request)
        pprint(api_response)
    except Avalara.SDK.ApiException as e:
        print("Exception when calling DutiesAndTaxesApi->calculate_landed_cost: %s\n" % e)

    # example passing only required values which don't have defaults set
    # and optional values
    try:
        # Calculate duty, tax, and fees
        api_response = api_instance.calculate_landed_cost(calculation_request, x_correlation_id=x_correlation_id, x_avalara_client=x_avalara_client)
        pprint(api_response)
    except Avalara.SDK.ApiException as e:
        print("Exception when calling DutiesAndTaxesApi->calculate_landed_cost: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **calculation_request** | [**CalculationRequest**](CalculationRequest.md)|  |
 **x_correlation_id** | **str**| Optional client-supplied identifier used to trace a single logical operation across systems.  When supplied, the value is propagated unchanged to every Avalara service involved in servicing the call and returned unchanged in the &#x60;X-Correlation-ID&#x60; response header. When omitted, the server generates one and propagates that instead — so a correlation id is always present and always returned.  Opaque to the server: it does not affect routing, caching, or the computed result, and it carries no idempotency guarantee. Reusing a value across unrelated calls is permitted but makes tracing ambiguous. A UUID is recommended.  | [optional]
 **x_avalara_client** | **str**| Optional caller identification, used for support diagnostics and usage analytics.  Convention is &#x60;AppName; AppVersion; Adapter; AdapterVersion; MachineName&#x60; — any component may be omitted. Purely informational: it does not affect authentication, routing, or the computed result.  | [optional]

### Return type

[**CalculationResponse**](CalculationResponse.md)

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

