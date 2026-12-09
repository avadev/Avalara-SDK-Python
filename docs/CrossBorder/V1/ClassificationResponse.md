# ClassificationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**destination_country** | **str** | ISO 3166-1 alpha-2. | 
**predictions** | [**List[ClassificationPrediction]**](ClassificationPrediction.md) | The most likely code. Currently at most one entry, and empty only when no code could be produced. It stays an array, highest confidence first, so returning more candidates later is not a contract change.  &#x60;mode: fast&#x60; does not reject text it cannot make sense of: even a string of random letters gets its best code, so &#x60;confidence&#x60; is the only sign the input was not understood. Treat a low confidence as a reason to review the code, not as an error the API would have raised.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.classification_response import ClassificationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ClassificationResponse from a JSON string
classification_response_instance = ClassificationResponse.from_json(json)
# print the JSON string representation of the object
print(ClassificationResponse.to_json())

# convert the object into a dict
classification_response_dict = classification_response_instance.to_dict()
# create an instance of ClassificationResponse from a dict
classification_response_from_dict = ClassificationResponse.from_dict(classification_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


