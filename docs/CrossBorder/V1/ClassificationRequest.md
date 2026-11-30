# ClassificationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 
**description** | **str** |  | [optional] 
**destination_country** | **str** | ISO 3166-1 alpha-2. | 
**category_paths** | **List[str]** | The product&#39;s merchandising categories, most general first — the breadcrumb a catalogue already holds. Optional everywhere, and worth sending: it moves classification a long way. The title &#x60;Dress&#x60; on its own resolves to 6204 (women&#39;s dresses); the same title under a cookware category lands outside apparel altogether.  One entry per category path. A category must not contain a semicolon (&#x60;;&#x60;); one that does is rejected.  Ignored by the prediction endpoints, which classify differently.  | [optional] 
**mode** | **str** | Which classifier answers. &#x60;fast&#x60;, the default, is the standard classifier. &#x60;enhanced&#x60; uses a deeper classifier and may be noticeably slower. An &#x60;enhanced&#x60; request is only ever answered by the enhanced classifier: when it is unavailable or busy the response is &#x60;503 sourceUnavailable&#x60;, and when it cannot place the product it is &#x60;422 unclassifiableCommodity&#x60; — never the standard classifier&#39;s code. A successful response has the same shape for both. Any other value is a &#x60;400&#x60;.  | [optional] [default to 'fast']

## Example

```python
from Avalara.SDK.models.CrossBorder.V1.classification_request import ClassificationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ClassificationRequest from a JSON string
classification_request_instance = ClassificationRequest.from_json(json)
# print the JSON string representation of the object
print(ClassificationRequest.to_json())

# convert the object into a dict
classification_request_dict = classification_request_instance.to_dict()
# create an instance of ClassificationRequest from a dict
classification_request_from_dict = ClassificationRequest.from_dict(classification_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


