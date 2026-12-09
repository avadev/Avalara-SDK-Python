# DescriptionEnhanceResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enhanced_description** | **str** | The customs-grade product description generated from the input. Generated text, not a determination — review before filing.  The rewrite adds no facts that were not in the input. In the example, the input \&quot;dress cotton womens knee length\&quot; gives a description that says cotton but no fibre percentage, and nothing about sleeves or knit construction.  | 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.description_enhance_response import DescriptionEnhanceResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DescriptionEnhanceResponse from a JSON string
description_enhance_response_instance = DescriptionEnhanceResponse.from_json(json)
# print the JSON string representation of the object
print(DescriptionEnhanceResponse.to_json())

# convert the object into a dict
description_enhance_response_dict = description_enhance_response_instance.to_dict()
# create an instance of DescriptionEnhanceResponse from a dict
description_enhance_response_from_dict = DescriptionEnhanceResponse.from_dict(description_enhance_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


