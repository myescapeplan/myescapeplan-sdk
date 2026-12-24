# DiscoveryDestinationScopeReceipt

Canonical trip geography, not the suggestions returned by the planner.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**destination_terms** | **List[str]** |  | [optional] 
**directional_scopes** | [**List[DirectionalDestinationScope]**](DirectionalDestinationScope.md) |  | [optional] 
**kind** | **str** |  | 
**required_destinations** | [**List[DiscoveryRequiredDestination]**](DiscoveryRequiredDestination.md) |  | [optional] 
**unresolved_destination_ids** | **List[str]** |  | [optional] 

## Example

```python
from myescapeplan.models.discovery_destination_scope_receipt import DiscoveryDestinationScopeReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryDestinationScopeReceipt from a JSON string
discovery_destination_scope_receipt_instance = DiscoveryDestinationScopeReceipt.from_json(json)
# print the JSON string representation of the object
print(DiscoveryDestinationScopeReceipt.to_json())

# convert the object into a dict
discovery_destination_scope_receipt_dict = discovery_destination_scope_receipt_instance.to_dict()
# create an instance of DiscoveryDestinationScopeReceipt from a dict
discovery_destination_scope_receipt_from_dict = DiscoveryDestinationScopeReceipt.from_dict(discovery_destination_scope_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


