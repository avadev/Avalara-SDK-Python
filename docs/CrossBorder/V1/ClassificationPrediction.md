# ClassificationPrediction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hs_code** | **str** | A tariff code, digits only, no separators. Either the 6-digit HS2022 subheading or a longer code in a destination&#39;s own tariff system — 10 digits for Canada (&#x60;CTCA&#x60;) and the US (&#x60;HTS&#x60;), 8 in some others.  Classifications return codes at their native length, untrimmed, and every &#x60;hsCode&#x60; input accepts that same range, so a code from one call can be passed straight to the next. The national code is worth keeping: a duty rate is set against that line, and a 6-digit subheading leaves the line to be chosen by whoever prices it.  | 
**confidence** | **float** | A value from &#x60;0&#x60; to &#x60;1&#x60; inclusive, always returned to 2 decimal places.  Ranked and comparable within a single response, but not a calibrated probability: values do not sum to 1 and should not be treated as likelihoods.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.classification_prediction import ClassificationPrediction

# TODO update the JSON string below
json = "{}"
# create an instance of ClassificationPrediction from a JSON string
classification_prediction_instance = ClassificationPrediction.from_json(json)
# print the JSON string representation of the object
print(ClassificationPrediction.to_json())

# convert the object into a dict
classification_prediction_dict = classification_prediction_instance.to_dict()
# create an instance of ClassificationPrediction from a dict
classification_prediction_from_dict = ClassificationPrediction.from_dict(classification_prediction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


