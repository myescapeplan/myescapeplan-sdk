# CalendarControlPeriod


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**anchor** | **str** |  | [optional] [default to 'calendar']
**count** | **int** |  | [optional] [default to 1]
**kind** | **str** |  | 
**offset** | **int** |  | [optional] [default to 0]
**unit** | **str** |  | 
**offset_weeks** | **int** |  | 
**shape** | [**WeekendShape**](WeekendShape.md) |  | [optional] 

## Example

```python
from myescapeplan.models.calendar_control_period import CalendarControlPeriod

# TODO update the JSON string below
json = "{}"
# create an instance of CalendarControlPeriod from a JSON string
calendar_control_period_instance = CalendarControlPeriod.from_json(json)
# print the JSON string representation of the object
print(CalendarControlPeriod.to_json())

# convert the object into a dict
calendar_control_period_dict = calendar_control_period_instance.to_dict()
# create an instance of CalendarControlPeriod from a dict
calendar_control_period_from_dict = CalendarControlPeriod.from_dict(calendar_control_period_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


