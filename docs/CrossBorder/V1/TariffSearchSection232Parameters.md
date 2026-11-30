# TariffSearchSection232Parameters

Optional US Section 232 inputs. Each material key (`steel`, `aluminum`, `copper`, case-insensitive) gives that material's share of the product value and its origin; a `US` origin exempts that material. `auto` limits the auto tariffs to one category.  These values are not range-checked. Shares should be decimal fractions that total at most 1, and `auto` one of the listed categories, but a request outside those rules is answered with a rate rather than rejected — so check them before sending. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto** | **str** | &#x60;AUTO&#x60;, &#x60;HEAVYVEHICLE&#x60;, &#x60;HEAVYVEHICLEPARTS&#x60; or &#x60;BUSES&#x60;. | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_section232_parameters import TariffSearchSection232Parameters

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchSection232Parameters from a JSON string
tariff_search_section232_parameters_instance = TariffSearchSection232Parameters.from_json(json)
# print the JSON string representation of the object
print(TariffSearchSection232Parameters.to_json())

# convert the object into a dict
tariff_search_section232_parameters_dict = tariff_search_section232_parameters_instance.to_dict()
# create an instance of TariffSearchSection232Parameters from a dict
tariff_search_section232_parameters_from_dict = TariffSearchSection232Parameters.from_dict(tariff_search_section232_parameters_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


