# WeeklyDatePattern


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**duration_days** | **int** |  | 
**end_weekday** | **int** |  | 
**recurrence** | **str** |  | [optional] [default to 'weekly']
**semantic_label** | **str** |  | [optional] 
**start_weekday** | **int** |  | 

## Example

```python
from myescapeplan.models.weekly_date_pattern import WeeklyDatePattern

# TODO update the JSON string below
json = "{}"
# create an instance of WeeklyDatePattern from a JSON string
weekly_date_pattern_instance = WeeklyDatePattern.from_json(json)
# print the JSON string representation of the object
print(WeeklyDatePattern.to_json())

# convert the object into a dict
weekly_date_pattern_dict = weekly_date_pattern_instance.to_dict()
# create an instance of WeeklyDatePattern from a dict
weekly_date_pattern_from_dict = WeeklyDatePattern.from_dict(weekly_date_pattern_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


