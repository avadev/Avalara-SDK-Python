# DescriptionEnhanceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 
**description** | **str** | Optional. The plain, unpolished product description to enhance into a customs-ready one.  Up to 1000 characters (lower than the 4000 the classification endpoints accept). What the item is, what it is made of, how it is made, and what it is for fit well within that. Longer input is rejected, not truncated.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.description_enhance_request import DescriptionEnhanceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DescriptionEnhanceRequest from a JSON string
description_enhance_request_instance = DescriptionEnhanceRequest.from_json(json)
# print the JSON string representation of the object
print(DescriptionEnhanceRequest.to_json())

# convert the object into a dict
description_enhance_request_dict = description_enhance_request_instance.to_dict()
# create an instance of DescriptionEnhanceRequest from a dict
description_enhance_request_from_dict = DescriptionEnhanceRequest.from_dict(description_enhance_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


