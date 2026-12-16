# DiscoveryRequiredDestination


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**canonical_id** | **UUID** |  | 
**display_label** | **str** |  | [optional] 

## Example

```python
from myescapeplan.models.discovery_required_destination import DiscoveryRequiredDestination

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryRequiredDestination from a JSON string
discovery_required_destination_instance = DiscoveryRequiredDestination.from_json(json)
# print the JSON string representation of the object
print(DiscoveryRequiredDestination.to_json())

# convert the object into a dict
discovery_required_destination_dict = discovery_required_destination_instance.to_dict()
# create an instance of DiscoveryRequiredDestination from a dict
discovery_required_destination_from_dict = DiscoveryRequiredDestination.from_dict(discovery_required_destination_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


