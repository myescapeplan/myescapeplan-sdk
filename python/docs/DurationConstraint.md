# DurationConstraint

Canonical stay-length authority plus authorship provenance.  This object says what is legal/preferred. It deliberately does not choose which durations the planner should enumerate.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allowed_days** | **List[int]** |  | [optional] [default to []]
**authored** | **bool** |  | [optional] [default to False]
**max_days** | **int** |  | [optional] 
**min_days** | **int** |  | [optional] 
**preferred_days** | **int** |  | [optional] 

## Example

```python
from myescapeplan.models.duration_constraint import DurationConstraint

# TODO update the JSON string below
json = "{}"
# create an instance of DurationConstraint from a JSON string
duration_constraint_instance = DurationConstraint.from_json(json)
# print the JSON string representation of the object
print(DurationConstraint.to_json())

# convert the object into a dict
duration_constraint_dict = duration_constraint_instance.to_dict()
# create an instance of DurationConstraint from a dict
duration_constraint_from_dict = DurationConstraint.from_dict(duration_constraint_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


