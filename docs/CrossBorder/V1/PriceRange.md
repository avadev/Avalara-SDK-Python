# PriceRange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min** | **str** | Non-negative decimal string, up to 4 decimal places.  Never a JSON number — &#x60;20.00&#x60; parses to &#x60;20&#x60;, losing scale, and float arithmetic breaks reconciliation against a broker&#39;s figures.  Negative values are rejected. No monetary field in this API is signed: declared values and shipment costs cannot be negative, and duty relief or preferential treatment is expressed as a lower rate rather than a negative cost component.  | 
**max** | **str** | Non-negative decimal string, up to 4 decimal places.  Never a JSON number — &#x60;20.00&#x60; parses to &#x60;20&#x60;, losing scale, and float arithmetic breaks reconciliation against a broker&#39;s figures.  Negative values are rejected. No monetary field in this API is signed: declared values and shipment costs cannot be negative, and duty relief or preferential treatment is expressed as a lower rate rather than a negative cost component.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.price_range import PriceRange

# TODO update the JSON string below
json = "{}"
# create an instance of PriceRange from a JSON string
price_range_instance = PriceRange.from_json(json)
# print the JSON string representation of the object
print(PriceRange.to_json())

# convert the object into a dict
price_range_dict = price_range_instance.to_dict()
# create an instance of PriceRange from a dict
price_range_from_dict = PriceRange.from_dict(price_range_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


