# TariffSearchFtaRate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fta_code** | **str** | The program code &#x60;ftaName&#x60; matches against. | [optional] 
**fta_name** | **str** |  | [optional] 
**fta_rate** | [**TariffSearchRate**](TariffSearchRate.md) |  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_fta_rate import TariffSearchFtaRate

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchFtaRate from a JSON string
tariff_search_fta_rate_instance = TariffSearchFtaRate.from_json(json)
# print the JSON string representation of the object
print(TariffSearchFtaRate.to_json())

# convert the object into a dict
tariff_search_fta_rate_dict = tariff_search_fta_rate_instance.to_dict()
# create an instance of TariffSearchFtaRate from a dict
tariff_search_fta_rate_from_dict = TariffSearchFtaRate.from_dict(tariff_search_fta_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


