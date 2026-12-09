# PricePredictionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** | ISO 4217. Defaults to &#x60;USD&#x60; when omitted. | [default to 'USD']
**basis** | **str** | Not a transaction value. Must not be used as a declared value on a customs entry.  | 
**unit** | **str** | What the range is priced per — an item, a pack, or a kilogram. | [optional] [default to 'perItem']
**price_range** | [**PriceRange**](PriceRange.md) |  | 
**confidence** | **float** | A value from &#x60;0&#x60; to &#x60;1&#x60; inclusive, always returned to 2 decimal places.  Ranked and comparable within a single response, but not a calibrated probability: values do not sum to 1 and should not be treated as likelihoods.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.price_prediction_response import PricePredictionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PricePredictionResponse from a JSON string
price_prediction_response_instance = PricePredictionResponse.from_json(json)
# print the JSON string representation of the object
print(PricePredictionResponse.to_json())

# convert the object into a dict
price_prediction_response_dict = price_prediction_response_instance.to_dict()
# create an instance of PricePredictionResponse from a dict
price_prediction_response_from_dict = PricePredictionResponse.from_dict(price_prediction_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


