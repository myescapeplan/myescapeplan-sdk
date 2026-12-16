# DiscoveryEventChoice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**destination_name** | **str** |  | [optional] 
**end** | **datetime** |  | [optional] 
**opportunity_id** | **str** |  | 
**source** | **str** |  | 
**start** | **datetime** |  | [optional] 
**title** | **str** |  | 

## Example

```python
from myescapeplan.models.discovery_event_choice import DiscoveryEventChoice

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryEventChoice from a JSON string
discovery_event_choice_instance = DiscoveryEventChoice.from_json(json)
# print the JSON string representation of the object
print(DiscoveryEventChoice.to_json())

# convert the object into a dict
discovery_event_choice_dict = discovery_event_choice_instance.to_dict()
# create an instance of DiscoveryEventChoice from a dict
discovery_event_choice_from_dict = DiscoveryEventChoice.from_dict(discovery_event_choice_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


