# TariffSearchRate

Rates are decimal strings, either fractions (`Percentage`) or amounts per `uom`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rate** | **str** |  | [optional] 
**formula** | **str** |  | [optional] 
**effective_rate** | **str** |  | [optional] 
**uom** | **str** |  | [optional] 
**currency** | **str** |  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_rate import TariffSearchRate

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchRate from a JSON string
tariff_search_rate_instance = TariffSearchRate.from_json(json)
# print the JSON string representation of the object
print(TariffSearchRate.to_json())

# convert the object into a dict
tariff_search_rate_dict = tariff_search_rate_instance.to_dict()
# create an instance of TariffSearchRate from a dict
tariff_search_rate_from_dict = TariffSearchRate.from_dict(tariff_search_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


