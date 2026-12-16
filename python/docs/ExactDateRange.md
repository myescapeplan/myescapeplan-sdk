# ExactDateRange

One authored exact trip alternative.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**end_date** | **date** |  | 
**start_date** | **date** |  | 

## Example

```python
from myescapeplan.models.exact_date_range import ExactDateRange

# TODO update the JSON string below
json = "{}"
# create an instance of ExactDateRange from a JSON string
exact_date_range_instance = ExactDateRange.from_json(json)
# print the JSON string representation of the object
print(ExactDateRange.to_json())

# convert the object into a dict
exact_date_range_dict = exact_date_range_instance.to_dict()
# create an instance of ExactDateRange from a dict
exact_date_range_from_dict = ExactDateRange.from_dict(exact_date_range_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


