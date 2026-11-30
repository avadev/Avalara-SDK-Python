# CooPrediction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**country_of_origin** | **str** | ISO 3166-1 alpha-2. | 
**confidence** | **float** | A value from &#x60;0&#x60; to &#x60;1&#x60; inclusive, always returned to 2 decimal places.  Ranked and comparable within a single response, but not a calibrated probability: values do not sum to 1 and should not be treated as likelihoods.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.coo_prediction import CooPrediction

# TODO update the JSON string below
json = "{}"
# create an instance of CooPrediction from a JSON string
coo_prediction_instance = CooPrediction.from_json(json)
# print the JSON string representation of the object
print(CooPrediction.to_json())

# convert the object into a dict
coo_prediction_dict = coo_prediction_instance.to_dict()
# create an instance of CooPrediction from a dict
coo_prediction_from_dict = CooPrediction.from_dict(coo_prediction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


