# TariffSnapshot

One dated tariff snapshot for the product, returned whole; the response is an array of these in date order, starting at the window's first date. The request fields are echoed; everything else is as of `effectiveDate`.  `cvds` and `adds` are present only when `hasCVD` and `hasADD` are `true`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ship_from** | **str** |  | [optional] 
**destination_country** | **str** |  | [optional] 
**country_of_origin** | **str** |  | [optional] 
**hs_code** | **str** | The code the snapshot was computed for, with any separators removed. | [optional] 
**title** | **str** |  | [optional] 
**manufacturer_name** | **str** |  | [optional] 
**shipment_type** | **str** |  | [optional] 
**effective_date** | **date** | The effective date this snapshot describes. | [optional] 
**effective_rate** | **str** | Total ad valorem duty as a decimal-fraction string (&#x60;\&quot;0.15\&quot;&#x60; is 15%): MFN, punitive and, where they apply, CVD/ADD. With &#x60;preferenceProgramApplicable&#x60;, it is only the selected FTA rate. With &#x60;postal&#x60;, it is only the punitive rates. Absent when a per-unit duty applies, since no single percentage then describes the duty.  | [optional] 
**effective_rate_formula** | **str** | How &#x60;effectiveRate&#x60; was assembled from the components below. | [optional] 
**duty** | [**TariffSearchDuty**](TariffSearchDuty.md) |  | [optional] 
**has_restrictions** | **bool** |  | [optional] 
**has_pga** | **bool** | Whether a partner government agency requirement applies at the destination. | [optional] 
**restrictions** | [**List[TariffSearchRestriction]**](TariffSearchRestriction.md) |  | [optional] 
**has_cvd** | **bool** |  | [optional] 
**cvds** | [**List[TariffSearchCvdAdd]**](TariffSearchCvdAdd.md) | Countervailing duty orders that cover the product. | [optional] 
**has_add** | **bool** |  | [optional] 
**adds** | [**List[TariffSearchCvdAdd]**](TariffSearchCvdAdd.md) | Anti-dumping duty orders that cover the product. | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.tariff_snapshot import TariffSnapshot

# TODO update the JSON string below
json = "{}"
# create an instance of TariffSnapshot from a JSON string
tariff_snapshot_instance = TariffSnapshot.from_json(json)
# print the JSON string representation of the object
print(TariffSnapshot.to_json())

# convert the object into a dict
tariff_snapshot_dict = tariff_snapshot_instance.to_dict()
# create an instance of TariffSnapshot from a dict
tariff_snapshot_from_dict = TariffSnapshot.from_dict(tariff_snapshot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


