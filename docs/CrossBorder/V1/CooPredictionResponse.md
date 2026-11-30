# CooPredictionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**basis** | **str** | What the number is. &#x60;statisticalPrior&#x60; means aggregate trade data for the product category — not evidence about the shipment in hand.  | 
**predictions** | [**List[CooPrediction]**](CooPrediction.md) | Ranked, highest confidence first. Empty when no country scores high enough to be useful.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.coo_prediction_response import CooPredictionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CooPredictionResponse from a JSON string
coo_prediction_response_instance = CooPredictionResponse.from_json(json)
# print the JSON string representation of the object
print(CooPredictionResponse.to_json())

# convert the object into a dict
coo_prediction_response_dict = coo_prediction_response_instance.to_dict()
# create an instance of CooPredictionResponse from a dict
coo_prediction_response_from_dict = CooPredictionResponse.from_dict(coo_prediction_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


