# WidgetPublishedHotelDisplay


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**List[PublicProductAction]**](PublicProductAction.md) |  | [optional] 
**property_type** | **str** |  | [optional] 
**title** | **str** |  | 

## Example

```python
from myescapeplan.models.widget_published_hotel_display import WidgetPublishedHotelDisplay

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetPublishedHotelDisplay from a JSON string
widget_published_hotel_display_instance = WidgetPublishedHotelDisplay.from_json(json)
# print the JSON string representation of the object
print(WidgetPublishedHotelDisplay.to_json())

# convert the object into a dict
widget_published_hotel_display_dict = widget_published_hotel_display_instance.to_dict()
# create an instance of WidgetPublishedHotelDisplay from a dict
widget_published_hotel_display_from_dict = WidgetPublishedHotelDisplay.from_dict(widget_published_hotel_display_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


