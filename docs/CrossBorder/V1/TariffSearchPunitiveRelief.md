# TariffSearchPunitiveRelief


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rate** | [**TariffSearchRate**](TariffSearchRate.md) |  | [optional] 
**hs_code99** | **str** |  | [optional] 
**relief_effect** | **str** |  | [optional] 
**applicability_summary** | **str** |  | [optional] 
**required_parameter** | **List[str]** | The &#x60;exemptions&#x60; claims this relief needs. | [optional] 
**status** | **str** |  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_punitive_relief import TariffSearchPunitiveRelief

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchPunitiveRelief from a JSON string
tariff_search_punitive_relief_instance = TariffSearchPunitiveRelief.from_json(json)
# print the JSON string representation of the object
print(TariffSearchPunitiveRelief.to_json())

# convert the object into a dict
tariff_search_punitive_relief_dict = tariff_search_punitive_relief_instance.to_dict()
# create an instance of TariffSearchPunitiveRelief from a dict
tariff_search_punitive_relief_from_dict = TariffSearchPunitiveRelief.from_dict(tariff_search_punitive_relief_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


