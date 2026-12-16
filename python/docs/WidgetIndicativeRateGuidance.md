# WidgetIndicativeRateGuidance


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **str** |  | 
**availability_verified** | **bool** |  | [optional] [default to False]
**basis** | **str** |  | 
**booking_enabled** | **bool** |  | [optional] [default to False]
**currency** | **str** |  | 
**disclosure** | **str** |  | 
**fees** | **str** |  | 
**live_verified** | **bool** |  | [optional] [default to False]
**meal** | **str** |  | 
**price_kind** | **str** |  | 
**taxes** | **str** |  | 

## Example

```python
from myescapeplan.models.widget_indicative_rate_guidance import WidgetIndicativeRateGuidance

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetIndicativeRateGuidance from a JSON string
widget_indicative_rate_guidance_instance = WidgetIndicativeRateGuidance.from_json(json)
# print the JSON string representation of the object
print(WidgetIndicativeRateGuidance.to_json())

# convert the object into a dict
widget_indicative_rate_guidance_dict = widget_indicative_rate_guidance_instance.to_dict()
# create an instance of WidgetIndicativeRateGuidance from a dict
widget_indicative_rate_guidance_from_dict = WidgetIndicativeRateGuidance.from_dict(widget_indicative_rate_guidance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


