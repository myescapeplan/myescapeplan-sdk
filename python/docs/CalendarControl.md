# CalendarControl


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**clear** | **bool** |  | [optional] [default to False]
**period** | [**CalendarControlPeriod**](CalendarControlPeriod.md) |  | [optional] 
**shape** | [**WeekendShape**](WeekendShape.md) |  | [optional] 

## Example

```python
from myescapeplan.models.calendar_control import CalendarControl

# TODO update the JSON string below
json = "{}"
# create an instance of CalendarControl from a JSON string
calendar_control_instance = CalendarControl.from_json(json)
# print the JSON string representation of the object
print(CalendarControl.to_json())

# convert the object into a dict
calendar_control_dict = calendar_control_instance.to_dict()
# create an instance of CalendarControl from a dict
calendar_control_from_dict = CalendarControl.from_dict(calendar_control_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


