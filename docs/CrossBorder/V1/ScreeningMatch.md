# ScreeningMatch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source_list_code** | **str** | Identifier of the list the match came from — the only provenance available per match. No enumeration of the lists consulted is returned, so a &#x60;clear&#x60; result does not state what was searched.  | 
**matched_entity_name** | **str** | The name as it appears on the source list. Compare it against the submitted &#x60;name&#x60; to judge whether the match is genuine.  | 
**confidence_score** | **int** | Match strength on a **0–100** scale — note this differs from the 0–1 &#x60;confidence&#x60; used by the prediction endpoints, and is passed through from the screening provider rather than rescaled.  Comparable between matches in the same response. The thresholds that map a score to &#x60;review&#x60; or &#x60;block&#x60; are applied server-side and are not returned, so a caller cannot tell how marginal a given decision was.  | 
**entity_type** | **str** | The listed entity&#39;s type as recorded by the source list. Not a closed enum: values vary by list and are passed through unmodified.  | 
**programs** | **List[str]** | Sanctions or restriction programmes the listed entity is designated under.  | [optional] 
**addresses** | [**List[ScreeningAddress]**](ScreeningAddress.md) | Addresses recorded against the listed entity. Often the fastest way for a reviewer to dismiss a false positive on a common name.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.screening_match import ScreeningMatch

# TODO update the JSON string below
json = "{}"
# create an instance of ScreeningMatch from a JSON string
screening_match_instance = ScreeningMatch.from_json(json)
# print the JSON string representation of the object
print(ScreeningMatch.to_json())

# convert the object into a dict
screening_match_dict = screening_match_instance.to_dict()
# create an instance of ScreeningMatch from a dict
screening_match_from_dict = ScreeningMatch.from_dict(screening_match_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


