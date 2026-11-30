# TariffSearchExemption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**value** | **str** | Omitted means &#x60;true&#x60;. &#x60;false&#x60; explicitly opts out. | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_exemption import TariffSearchExemption

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchExemption from a JSON string
tariff_search_exemption_instance = TariffSearchExemption.from_json(json)
# print the JSON string representation of the object
print(TariffSearchExemption.to_json())

# convert the object into a dict
tariff_search_exemption_dict = tariff_search_exemption_instance.to_dict()
# create an instance of TariffSearchExemption from a dict
tariff_search_exemption_from_dict = TariffSearchExemption.from_dict(tariff_search_exemption_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


