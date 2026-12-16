# DateWindow

One authored flexible calendar window.  A legal candidate trip must fit wholly inside one positive DateWindow. Optional preferred endpoints are ranking hints only and never widen legality.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**end_date** | **date** |  | 
**preferred_end_date** | **date** |  | [optional] 
**preferred_start_date** | **date** |  | [optional] 
**start_date** | **date** |  | 

## Example

```python
from myescapeplan.models.date_window import DateWindow

# TODO update the JSON string below
json = "{}"
# create an instance of DateWindow from a JSON string
date_window_instance = DateWindow.from_json(json)
# print the JSON string representation of the object
print(DateWindow.to_json())

# convert the object into a dict
date_window_dict = date_window_instance.to_dict()
# create an instance of DateWindow from a dict
date_window_from_dict = DateWindow.from_dict(date_window_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


