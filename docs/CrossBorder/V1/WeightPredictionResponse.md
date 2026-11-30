# WeightPredictionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**unit** | **str** | Unit of &#x60;weightRange.min&#x60; and &#x60;weightRange.max&#x60;, echoing the requested &#x60;unit&#x60;. Scopes the whole response; not nested inside &#x60;weightRange&#x60;. The underlying estimate is in kilograms (kg) and converted to this unit.  | 
**basis** | **str** | An estimate. Must be replaced by an actual measurement before a declaration.  | 
**weight_range** | [**WeightRange**](WeightRange.md) |  | 
**confidence** | **float** | A value from &#x60;0&#x60; to &#x60;1&#x60; inclusive, always returned to 2 decimal places.  Ranked and comparable within a single response, but not a calibrated probability: values do not sum to 1 and should not be treated as likelihoods.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.weight_prediction_response import WeightPredictionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of WeightPredictionResponse from a JSON string
weight_prediction_response_instance = WeightPredictionResponse.from_json(json)
# print the JSON string representation of the object
print(WeightPredictionResponse.to_json())

# convert the object into a dict
weight_prediction_response_dict = weight_prediction_response_instance.to_dict()
# create an instance of WeightPredictionResponse from a dict
weight_prediction_response_from_dict = WeightPredictionResponse.from_dict(weight_prediction_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


