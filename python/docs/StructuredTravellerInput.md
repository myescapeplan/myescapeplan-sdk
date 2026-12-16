# StructuredTravellerInput

Explicit transport-authored party; never accept model evidence from a client.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adult_ages** | **List[int]** |  | [optional] [default to []]
**adults** | [**StructuredCountInput**](StructuredCountInput.md) |  | [optional] 
**child_ages** | **List[int]** |  | [optional] [default to []]
**children** | [**StructuredCountInput**](StructuredCountInput.md) |  | [optional] 
**complete** | **bool** |  | [optional] [default to False]
**total** | [**StructuredCountInput**](StructuredCountInput.md) |  | [optional] 

## Example

```python
from myescapeplan.models.structured_traveller_input import StructuredTravellerInput

# TODO update the JSON string below
json = "{}"
# create an instance of StructuredTravellerInput from a JSON string
structured_traveller_input_instance = StructuredTravellerInput.from_json(json)
# print the JSON string representation of the object
print(StructuredTravellerInput.to_json())

# convert the object into a dict
structured_traveller_input_dict = structured_traveller_input_instance.to_dict()
# create an instance of StructuredTravellerInput from a dict
structured_traveller_input_from_dict = StructuredTravellerInput.from_dict(structured_traveller_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


