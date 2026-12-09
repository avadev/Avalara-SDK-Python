# PricePredictionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commodity** | [**Commodity**](Commodity.md) |  | 
**destination_country** | **str** | ISO 3166-1 alpha-2. | [optional] 
**currency** | **str** | ISO 4217. Defaults to &#x60;USD&#x60; when omitted. | [optional] [default to 'USD']
**max_predictions** | **int** | How many of the model&#39;s candidate estimates the range is built from.  Unlike &#x60;/coo-predictions&#x60;, this does not lengthen a list — the response is a range either way. Raising it widens the span to cover the alternatives the model also considered; lowering it narrows towards its single best answer, and at &#x60;1&#x60; the range collapses to a point where &#x60;min&#x60; equals &#x60;max&#x60;.  Expect wide ranges at the default: each extra candidate can widen the range several times over. For a narrower range, lower &#x60;maxPredictions&#x60;.  | [optional] [default to 3]

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.price_prediction_request import PricePredictionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PricePredictionRequest from a JSON string
price_prediction_request_instance = PricePredictionRequest.from_json(json)
# print the JSON string representation of the object
print(PricePredictionRequest.to_json())

# convert the object into a dict
price_prediction_request_dict = price_prediction_request_instance.to_dict()
# create an instance of PricePredictionRequest from a dict
price_prediction_request_from_dict = PricePredictionRequest.from_dict(price_prediction_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


