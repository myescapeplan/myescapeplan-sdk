# StructuredCountInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** |  | 
**values** | **List[int]** |  | 

## Example

```python
from myescapeplan.models.structured_count_input import StructuredCountInput

# TODO update the JSON string below
json = "{}"
# create an instance of StructuredCountInput from a JSON string
structured_count_input_instance = StructuredCountInput.from_json(json)
# print the JSON string representation of the object
print(StructuredCountInput.to_json())

# convert the object into a dict
structured_count_input_dict = structured_count_input_instance.to_dict()
# create an instance of StructuredCountInput from a dict
structured_count_input_from_dict = StructuredCountInput.from_dict(structured_count_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


