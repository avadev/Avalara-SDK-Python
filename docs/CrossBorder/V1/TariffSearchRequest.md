# TariffSearchRequest

One product's lane and tariff code. Every rule on these fields is applied by the compliance engine, not by schema validation here: a malformed request is a `400 invalidRequest`, an unknown country or HS code a `422 unknownCountry` / `unknownHsCode`, and a lane rule (`postal` outside the US, an unmatched `ftaName`) a `422 unsupportedRoute`. `detail` names the rule. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ship_from** | **str** | ISO 3166-1 alpha-2 country the goods are exported from. | 
**destination_country** | **str** | ISO 3166-1 alpha-2 country of import. Must be a country with a tariff schedule; &#x60;US&#x60; when &#x60;shipmentType&#x60; is &#x60;postal&#x60;.  | 
**country_of_origin** | **str** | Optional. ISO 3166-1 alpha-2 country of manufacture. | [optional] 
**hs_code** | **str** | The destination&#39;s national tariff code, 6 to 20 digits. Separators such as dots are removed. The code must exist in the destination&#39;s schedule at the length that schedule uses (10 digits for the US): a 6-digit subheading, or a national code the destination does not have, is &#x60;422 unknownHsCode&#x60;.  | 
**title** | **str** | Optional. The product name. | [optional] 
**manufacturer_name** | **str** | Optional. Echoed back unchanged; it does not affect the result. CVD/ADD rates are often producer-specific, and &#x60;cvds&#x60;/&#x60;adds&#x60; list every order for the lane with its own &#x60;manufacturerName&#x60;, so pick the row for your producer, or the \&quot;ALL COMPANIES\&quot; row if none matches.  | [optional] 
**shipment_type** | **str** | Optional, with no default. &#x60;postal&#x60; (US imports only) applies US inbound postal duty treatment: punitive duties only, no CVD/ADD or FTA. &#x60;courier&#x60;, or omitting the field, applies standard duty treatment.  | [optional] 
**preference_program_applicable** | **bool** | Optional. When &#x60;true&#x60;, the top-level &#x60;effectiveRate&#x60; is only the selected preferential (FTA) rate: the rate for &#x60;ftaName&#x60; if given, otherwise the lowest percentage FTA rate. The full duty breakdown is still returned. Ignored for &#x60;postal&#x60;.  | [optional] 
**fta_name** | **str** | Optional, and read only when &#x60;preferenceProgramApplicable&#x60; is &#x60;true&#x60;. A name that matches none of the product&#39;s FTA rates is a &#x60;422 unsupportedRoute&#x60;.  | [optional] 
**section232_parameters** | [**TariffSearchSection232Parameters**](TariffSearchSection232Parameters.md) |  | [optional] 
**exemptions** | [**List[TariffSearchExemption]**](TariffSearchExemption.md) | Optional. Punitive-duty exemptions claimed, each a flag named for its Chapter 99 provision. A claim only satisfies the exemption&#39;s claim requirement; whether it applies still depends on the exemption&#39;s own rules.  | [optional] 
**start_date** | **date** | Optional. The first effective date to search, &#x60;YYYY-MM-DD&#x60;; the first snapshot is the one in effect on this date. Defaults to today. Omit both dates for a single snapshot at today&#39;s rates.  | [optional] 
**end_date** | **date** | Optional. The last effective date to search, &#x60;YYYY-MM-DD&#x60;. Defaults to today. Must not be before &#x60;startDate&#x60; (&#x60;400 invalidRequest&#x60;). The response adds a snapshot for each date after &#x60;startDate&#x60;, up to this one, on which the tariff engine reports a change.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_request import TariffSearchRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchRequest from a JSON string
tariff_search_request_instance = TariffSearchRequest.from_json(json)
# print the JSON string representation of the object
print(TariffSearchRequest.to_json())

# convert the object into a dict
tariff_search_request_dict = tariff_search_request_instance.to_dict()
# create an instance of TariffSearchRequest from a dict
tariff_search_request_from_dict = TariffSearchRequest.from_dict(tariff_search_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


