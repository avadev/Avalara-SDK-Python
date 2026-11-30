# TariffSearchDuty

Absent when no duty rate was found for the code. Restrictions are still reported.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calculation_basis** | **str** | What the duty is assessed on, for example &#x60;CIF&#x60; or &#x60;FOB&#x60;. | [optional] 
**mfn** | [**TariffSearchRate**](TariffSearchRate.md) |  | [optional] 
**has_punitive_rate** | **bool** |  | [optional] 
**punitive_rates** | [**List[TariffSearchPunitiveRate]**](TariffSearchPunitiveRate.md) |  | [optional] 
**has_fta_rate** | **bool** |  | [optional] 
**fta_rates** | [**List[TariffSearchFtaRate]**](TariffSearchFtaRate.md) |  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_duty import TariffSearchDuty

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchDuty from a JSON string
tariff_search_duty_instance = TariffSearchDuty.from_json(json)
# print the JSON string representation of the object
print(TariffSearchDuty.to_json())

# convert the object into a dict
tariff_search_duty_dict = tariff_search_duty_instance.to_dict()
# create an instance of TariffSearchDuty from a dict
tariff_search_duty_from_dict = TariffSearchDuty.from_dict(tariff_search_duty_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


