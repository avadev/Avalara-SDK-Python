# ScreeningRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parties** | [**List[ScreeningParty]**](ScreeningParty.md) | One or more parties to screen in a single call. Each is screened independently and gets its own entry in &#x60;results&#x60;, in the same order.  Capped at 5: a shipment typically involves a handful of named parties, not a batch. Note that the roll-up &#x60;decision&#x60; covers only the parties in this request, so a caller splitting a longer list across calls must combine the severities themselves.  | 
**max_matches** | **int** | Maximum matches returned per party. Ranked by &#x60;confidenceScore&#x60;, highest first, so a lower value truncates the weakest matches rather than sampling arbitrarily.  | [optional] [default to 5]

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.screening_request import ScreeningRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ScreeningRequest from a JSON string
screening_request_instance = ScreeningRequest.from_json(json)
# print the JSON string representation of the object
print(ScreeningRequest.to_json())

# convert the object into a dict
screening_request_dict = screening_request_instance.to_dict()
# create an instance of ScreeningRequest from a dict
screening_request_from_dict = ScreeningRequest.from_dict(screening_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


