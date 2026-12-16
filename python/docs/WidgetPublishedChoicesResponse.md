# WidgetPublishedChoicesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display** | [**Dict[str, WidgetPublishedHotelDisplay]**](WidgetPublishedHotelDisplay.md) |  | [optional] 
**indicative_guidance** | [**Dict[str, WidgetIndicativeRateGuidance]**](WidgetIndicativeRateGuidance.md) |  | [optional] 
**live_verified** | **bool** |  | [optional] [default to False]
**products** | [**List[WidgetPublishedProductChoice]**](WidgetPublishedProductChoice.md) |  | [optional] 

## Example

```python
from myescapeplan.models.widget_published_choices_response import WidgetPublishedChoicesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetPublishedChoicesResponse from a JSON string
widget_published_choices_response_instance = WidgetPublishedChoicesResponse.from_json(json)
# print the JSON string representation of the object
print(WidgetPublishedChoicesResponse.to_json())

# convert the object into a dict
widget_published_choices_response_dict = widget_published_choices_response_instance.to_dict()
# create an instance of WidgetPublishedChoicesResponse from a dict
widget_published_choices_response_from_dict = WidgetPublishedChoicesResponse.from_dict(widget_published_choices_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


