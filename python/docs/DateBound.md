# DateBound

Independent authority for one trip endpoint.  Full exact trips belong in ``exact_date_ranges``. ``exact`` remains useful for one-sided authored constraints such as \"leave on 10 September\" or \"return on 20 September\".

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**earliest** | **date** |  | [optional] 
**exact** | **date** |  | [optional] 
**latest** | **date** |  | [optional] 
**preferred** | **date** |  | [optional] 

## Example

```python
from myescapeplan.models.date_bound import DateBound

# TODO update the JSON string below
json = "{}"
# create an instance of DateBound from a JSON string
date_bound_instance = DateBound.from_json(json)
# print the JSON string representation of the object
print(DateBound.to_json())

# convert the object into a dict
date_bound_dict = date_bound_instance.to_dict()
# create an instance of DateBound from a dict
date_bound_from_dict = DateBound.from_dict(date_bound_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


