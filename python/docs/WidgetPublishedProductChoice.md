# WidgetPublishedProductChoice

A visitor can pick identity only; its authority comes from owned artifacts.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adapter** | **str** |  | [optional] [default to 'hotel']
**external_id** | **str** |  | 
**revision** | **int** |  | 

## Example

```python
from myescapeplan.models.widget_published_product_choice import WidgetPublishedProductChoice

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetPublishedProductChoice from a JSON string
widget_published_product_choice_instance = WidgetPublishedProductChoice.from_json(json)
# print the JSON string representation of the object
print(WidgetPublishedProductChoice.to_json())

# convert the object into a dict
widget_published_product_choice_dict = widget_published_product_choice_instance.to_dict()
# create an instance of WidgetPublishedProductChoice from a dict
widget_published_product_choice_from_dict = WidgetPublishedProductChoice.from_dict(widget_published_product_choice_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


