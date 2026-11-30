# TariffSearchCvdAdd


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**product_name** | **str** |  | [optional] 
**manufacturer_name** | **str** | The producer this rate applies to, or an \&quot;ALL COMPANIES\&quot; catch-all. | [optional] 
**rate** | [**TariffSearchRate**](TariffSearchRate.md) |  | [optional] 
**notes** | **str** |  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_cvd_add import TariffSearchCvdAdd

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchCvdAdd from a JSON string
tariff_search_cvd_add_instance = TariffSearchCvdAdd.from_json(json)
# print the JSON string representation of the object
print(TariffSearchCvdAdd.to_json())

# convert the object into a dict
tariff_search_cvd_add_dict = tariff_search_cvd_add_instance.to_dict()
# create an instance of TariffSearchCvdAdd from a dict
tariff_search_cvd_add_from_dict = TariffSearchCvdAdd.from_dict(tariff_search_cvd_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


