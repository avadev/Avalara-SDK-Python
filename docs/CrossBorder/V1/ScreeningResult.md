# ScreeningResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**decision** | [**ScreeningDecision**](ScreeningDecision.md) |  | 
**input_party** | [**ScreeningParty**](ScreeningParty.md) | The submitted party, echoed. With multiple parties in one request this is what ties a result back to its input, and it is what a caller should retain as the record of what was screened.  | 
**matches** | [**List[ScreeningMatch]**](ScreeningMatch.md) | Matches for this party, ranked by &#x60;confidenceScore&#x60; descending. Empty when the decision is &#x60;clear&#x60;, including a &#x60;clear&#x60; a reviewer reached by overriding a &#x60;review&#x60; or &#x60;block&#x60;. The screening provider also scores weaker candidates for every party; on a &#x60;clear&#x60; they are not matches and are not returned.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.screening_result import ScreeningResult

# TODO update the JSON string below
json = "{}"
# create an instance of ScreeningResult from a JSON string
screening_result_instance = ScreeningResult.from_json(json)
# print the JSON string representation of the object
print(ScreeningResult.to_json())

# convert the object into a dict
screening_result_dict = screening_result_instance.to_dict()
# create an instance of ScreeningResult from a dict
screening_result_from_dict = ScreeningResult.from_dict(screening_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


