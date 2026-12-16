# PublicWeekendPeriod


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** |  | 
**offset_weeks** | **int** |  | 
**shape** | [**WeekendShape**](WeekendShape.md) |  | [optional] 

## Example

```python
from myescapeplan.models.public_weekend_period import PublicWeekendPeriod

# TODO update the JSON string below
json = "{}"
# create an instance of PublicWeekendPeriod from a JSON string
public_weekend_period_instance = PublicWeekendPeriod.from_json(json)
# print the JSON string representation of the object
print(PublicWeekendPeriod.to_json())

# convert the object into a dict
public_weekend_period_dict = public_weekend_period_instance.to_dict()
# create an instance of PublicWeekendPeriod from a dict
public_weekend_period_from_dict = PublicWeekendPeriod.from_dict(public_weekend_period_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


