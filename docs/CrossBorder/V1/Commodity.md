# Commodity

Shared product descriptor. Identical shape across all endpoints.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 
**description** | **str** | Strongly recommended. Construction and fibre composition drive both chapter and subheading selection and cannot be inferred from a title.  | [optional] 
**category_paths** | **List[str]** | The product&#39;s merchandising categories, most general first — the breadcrumb a catalogue already holds. Optional everywhere, and worth sending: it moves classification a long way. The title &#x60;Dress&#x60; on its own resolves to 6204 (women&#39;s dresses); the same title under a cookware category lands outside apparel altogether.  One entry per category path. A category must not contain a semicolon (&#x60;;&#x60;); one that does is rejected.  Ignored by the prediction endpoints, which classify differently.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.commodity import Commodity

# TODO update the JSON string below
json = "{}"
# create an instance of Commodity from a JSON string
commodity_instance = Commodity.from_json(json)
# print the JSON string representation of the object
print(Commodity.to_json())

# convert the object into a dict
commodity_dict = commodity_instance.to_dict()
# create an instance of Commodity from a dict
commodity_from_dict = Commodity.from_dict(commodity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


