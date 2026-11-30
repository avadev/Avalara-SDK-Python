# TariffSearchRestriction

One import, export or carrier restriction at the destination. Only the commonest fields are listed. PGA determinations and UFLPA risk records carry further explanatory fields, which are returned as they are. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**regulation** | **str** | PROHIBITED, RESTRICTED, LICENCE or DOCUMENT. | [optional] 
**compliance_message** | **str** |  | [optional] 
**condition** | **str** | If present, the restriction applies only when this condition holds. | [optional] 
**hs_code** | **str** |  | [optional] 
**government_agency** | **str** |  | [optional] 
**pga_code** | **str** |  | [optional] 
**agency_code** | **str** |  | [optional] 
**program_code** | **str** |  | [optional] 
**record_type** | **str** |  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_search_restriction import TariffSearchRestriction

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSearchRestriction from a JSON string
tariff_search_restriction_instance = TariffSearchRestriction.from_json(json)
# print the JSON string representation of the object
print(TariffSearchRestriction.to_json())

# convert the object into a dict
tariff_search_restriction_dict = tariff_search_restriction_instance.to_dict()
# create an instance of TariffSearchRestriction from a dict
tariff_search_restriction_from_dict = TariffSearchRestriction.from_dict(tariff_search_restriction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


