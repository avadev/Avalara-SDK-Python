# ScreeningAddress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address_raw** | **str** | Unparsed address line. No component breakdown is required; the address is used as an additional matching signal, not as a validated postal address.  | 
**country_code** | **str** | ISO 3166-1 alpha-2. | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.screening_address import ScreeningAddress

# TODO update the JSON string below
json = "{}"
# create an instance of ScreeningAddress from a JSON string
screening_address_instance = ScreeningAddress.from_json(json)
# print the JSON string representation of the object
print(ScreeningAddress.to_json())

# convert the object into a dict
screening_address_dict = screening_address_instance.to_dict()
# create an instance of ScreeningAddress from a dict
screening_address_from_dict = ScreeningAddress.from_dict(screening_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


