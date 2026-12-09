# Weight

Net weight of the article — the goods alone, excluding packaging. This is the basis specific-rate duty is assessed on.  **Per single unit, not per line.** For `quantity: 2` and `value: 400, unit: g`, the line weighs 800 g in total. Stating it per unit keeps the field independent of `quantity`, and it is the form specific duty rates are expressed in. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **float** |  | 
**unit** | **str** | Required and has no default. Stated explicitly because &#x60;g&#x60; and &#x60;kg&#x60; differ by a factor of 1000 on a value that feeds specific-rate duty, so an assumed unit is a silent misdeclaration rather than a rounding error.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.weight import Weight

# TODO update the JSON string below
json = "{}"
# create an instance of Weight from a JSON string
weight_instance = Weight.from_json(json)
# print the JSON string representation of the object
print(Weight.to_json())

# convert the object into a dict
weight_dict = weight_instance.to_dict()
# create an instance of Weight from a dict
weight_from_dict = Weight.from_dict(weight_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


