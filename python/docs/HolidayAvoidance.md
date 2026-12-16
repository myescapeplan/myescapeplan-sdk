# HolidayAvoidance

Backend-owned public-holiday preference; country-level only.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**countries** | **List[str]** |  | [optional] [default to []]
**destination** | **bool** |  | [optional] [default to False]
**origin** | **bool** |  | [optional] [default to False]
**unresolved_countries** | **List[str]** |  | [optional] [default to []]

## Example

```python
from myescapeplan.models.holiday_avoidance import HolidayAvoidance

# TODO update the JSON string below
json = "{}"
# create an instance of HolidayAvoidance from a JSON string
holiday_avoidance_instance = HolidayAvoidance.from_json(json)
# print the JSON string representation of the object
print(HolidayAvoidance.to_json())

# convert the object into a dict
holiday_avoidance_dict = holiday_avoidance_instance.to_dict()
# create an instance of HolidayAvoidance from a dict
holiday_avoidance_from_dict = HolidayAvoidance.from_dict(holiday_avoidance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


