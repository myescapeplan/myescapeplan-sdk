# SchoolBreakSelection

Use only when the traveller's school follows this published calendar.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_revision** | **str** |  | 
**jurisdiction** | **str** |  | 
**term** | **str** |  | 

## Example

```python
from myescapeplan.models.school_break_selection import SchoolBreakSelection

# TODO update the JSON string below
json = "{}"
# create an instance of SchoolBreakSelection from a JSON string
school_break_selection_instance = SchoolBreakSelection.from_json(json)
# print the JSON string representation of the object
print(SchoolBreakSelection.to_json())

# convert the object into a dict
school_break_selection_dict = school_break_selection_instance.to_dict()
# create an instance of SchoolBreakSelection from a dict
school_break_selection_from_dict = SchoolBreakSelection.from_dict(school_break_selection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


