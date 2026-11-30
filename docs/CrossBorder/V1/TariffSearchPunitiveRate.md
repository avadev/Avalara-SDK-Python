# TariffSearchPunitiveRate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rate** | [**TariffSearchRate**](TariffSearchRate.md) |  | [optional] 
**applies_under_deminimis** | **bool** |  | [optional] 
**hs_code99** | **str** | The Chapter 99 code for this punitive duty. | [optional] 
**rate_label** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**applicability** | **str** | The duty types this punitive rate applies to. | [optional] 
**calculation_method** | **str** |  | [optional] 
**stackable** | **bool** | Applied on top of all other duty components. | [optional] 
**tax_on_tax** | **bool** | Compounded rather than added. | [optional] 
**notes** | **str** | How the rate was derived, for example from &#x60;section232Parameters&#x60;. | [optional] 
**reliefs** | [**List[TariffSearchPunitiveRelief]**](TariffSearchPunitiveRelief.md) | Exemptions or overrides evaluated for this line. Present only when one was. | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_punitive_rate import TariffSearchPunitiveRate

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchPunitiveRate from a JSON string
tariff_search_punitive_rate_instance = TariffSearchPunitiveRate.from_json(json)
# print the JSON string representation of the object
print(TariffSearchPunitiveRate.to_json())

# convert the object into a dict
tariff_search_punitive_rate_dict = tariff_search_punitive_rate_instance.to_dict()
# create an instance of TariffSearchPunitiveRate from a dict
tariff_search_punitive_rate_from_dict = TariffSearchPunitiveRate.from_dict(tariff_search_punitive_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


