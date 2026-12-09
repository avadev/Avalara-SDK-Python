# TariffSearchSection232Material


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**percentage** | **float** | Share of the product value, as a decimal fraction between 0 and 1. | [optional] 
**coo** | **str** | ISO 3166-1 alpha-2 origin of the material. | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_section232_material import TariffSearchSection232Material

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchSection232Material from a JSON string
tariff_search_section232_material_instance = TariffSearchSection232Material.from_json(json)
# print the JSON string representation of the object
print(TariffSearchSection232Material.to_json())

# convert the object into a dict
tariff_search_section232_material_dict = tariff_search_section232_material_instance.to_dict()
# create an instance of TariffSearchSection232Material from a dict
tariff_search_section232_material_from_dict = TariffSearchSection232Material.from_dict(tariff_search_section232_material_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


