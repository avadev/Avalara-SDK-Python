# ScreeningParty

One party to screen. A person and an organisation are separate parties, even when they share an address — a natural person and a legal entity are listed independently on sanctions and denied-party lists, and screening them as one blended record would blur both results. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The party&#39;s name as it should be matched. For &#x60;person&#x60;, the full name; for &#x60;org&#x60;, the registered or trading name.  | 
**party_type** | **str** | Selects which list records the party is matched against. Screening an organisation as a &#x60;person&#x60;, or the reverse, degrades matching in both directions.  | 
**country** | **str** | ISO 3166-1 alpha-2. | [optional] 
**addresses** | [**List[ScreeningAddress]**](ScreeningAddress.md) | Optional. Known addresses for this party. Supplying the same address on both a &#x60;person&#x60; and an &#x60;org&#x60; party is normal and expected — it is how a named individual at a named company is expressed.  | [optional] 

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.screening_party import ScreeningParty

# TODO update the JSON string below
json = "{}"
# create an instance of ScreeningParty from a JSON string
screening_party_instance = ScreeningParty.from_json(json)
# print the JSON string representation of the object
print(ScreeningParty.to_json())

# convert the object into a dict
screening_party_dict = screening_party_instance.to_dict()
# create an instance of ScreeningParty from a dict
screening_party_from_dict = ScreeningParty.from_dict(screening_party_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


