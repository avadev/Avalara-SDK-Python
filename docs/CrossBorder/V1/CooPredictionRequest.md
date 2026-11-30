# CooPredictionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commodity** | [**Commodity**](Commodity.md) |  | 
**max_predictions** | **int** |  | [optional] [default to 3]

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.coo_prediction_request import CooPredictionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CooPredictionRequest from a JSON string
coo_prediction_request_instance = CooPredictionRequest.from_json(json)
# print the JSON string representation of the object
print(CooPredictionRequest.to_json())

# convert the object into a dict
coo_prediction_request_dict = coo_prediction_request_instance.to_dict()
# create an instance of CooPredictionRequest from a dict
coo_prediction_request_from_dict = CooPredictionRequest.from_dict(coo_prediction_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


