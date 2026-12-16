# InterpretationHealth


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**issues** | **List[str]** |  | [optional] 
**source** | **str** |  | 

## Example

```python
from myescapeplan.models.interpretation_health import InterpretationHealth

# TODO update the JSON string below
json = "{}"
# create an instance of InterpretationHealth from a JSON string
interpretation_health_instance = InterpretationHealth.from_json(json)
# print the JSON string representation of the object
print(InterpretationHealth.to_json())

# convert the object into a dict
interpretation_health_dict = interpretation_health_instance.to_dict()
# create an instance of InterpretationHealth from a dict
interpretation_health_from_dict = InterpretationHealth.from_dict(interpretation_health_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


