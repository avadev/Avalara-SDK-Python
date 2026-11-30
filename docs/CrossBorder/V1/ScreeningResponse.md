# ScreeningResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**decision** | [**ScreeningDecision**](ScreeningDecision.md) | The **most severe** decision across every party in &#x60;results&#x60; — &#x60;block&#x60; if any party is blocked, otherwise &#x60;review&#x60; if any needs review, otherwise &#x60;clear&#x60;.  Provided so a caller can gate a shipment on one field. It is a roll-up, not a substitute for reading &#x60;results&#x60;: a &#x60;review&#x60; here does not say which party caused it, and a reviewer needs the per-party detail to adjudicate.  | 
**results** | [**List[ScreeningResult]**](ScreeningResult.md) | One entry per requested party, in request order.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.screening_response import ScreeningResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ScreeningResponse from a JSON string
screening_response_instance = ScreeningResponse.from_json(json)
# print the JSON string representation of the object
print(ScreeningResponse.to_json())

# convert the object into a dict
screening_response_dict = screening_response_instance.to_dict()
# create an instance of ScreeningResponse from a dict
screening_response_from_dict = ScreeningResponse.from_dict(screening_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


