# CalculationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** | ISO 4217. Defaults to &#x60;USD&#x60; when omitted. | [default to 'USD']
**destination_region** | [**RegionCode**](RegionCode.md) | Echoed when supplied on the request. Absent means no sub-national tax was assessed. Returned so a caller can confirm which jurisdiction the result covers.  | [optional] 
**cost_components** | [**List[CostComponent]**](CostComponent.md) | Basket-level charges assessed on the shipment as a whole, which do not attribute to any single line — customs clearance, brokerage, disbursement, and similar.  **These do not duplicate &#x60;items[].costComponents&#x60;.** The two arrays are disjoint: a charge appears in exactly one of them. Anything assessed against a line&#39;s goods or its allocated share of freight is returned on that line; anything assessed once per shipment is returned here. Summing both is correct and does not double-count.  Components here normally carry &#x60;target: shipment&#x60;. An empty array means no shipment-level charge applied.  | 
**items** | [**List[CalculationResponseItem]**](CalculationResponseItem.md) |  | 
**additional_info** | **str** | Why gift relief applied or not, returned only when the request&#39;s &#x60;natureType&#x60; is &#x60;31&#x60;: a reason code, a colon and a sentence (&#x60;GIFT_EXEMPT_US&#x60;, &#x60;GIFT_OVER_LIMIT&#x60;, &#x60;GIFT_EXCISE_EXCLUDED&#x60;, ...). An exempt gift has its duty and tax components at &#x60;0.00&#x60;; fees stay. Absent when the request is not a gift.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.calculation_response import CalculationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CalculationResponse from a JSON string
calculation_response_instance = CalculationResponse.from_json(json)
# print the JSON string representation of the object
print(CalculationResponse.to_json())

# convert the object into a dict
calculation_response_dict = calculation_response_instance.to_dict()
# create an instance of CalculationResponse from a dict
calculation_response_from_dict = CalculationResponse.from_dict(calculation_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


