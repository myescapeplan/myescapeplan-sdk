# BusinessDiscoveryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**discovery_id** | **str** |  | 
**expires_at** | **datetime** |  | 
**idempotency_key** | **str** |  | [optional] 
**interpreted_request** | [**BusinessDiscoveryInterpretation**](BusinessDiscoveryInterpretation.md) |  | 
**meta** | [**DiscoveryMeta**](DiscoveryMeta.md) |  | [optional] 
**opportunities** | [**List[BusinessDiscoveryOpportunity]**](BusinessDiscoveryOpportunity.md) |  | [optional] 
**reason** | **str** |  | [optional] 
**request_id** | **str** |  | 
**resolved_origin** | [**ResolvedOriginReceipt**](ResolvedOriginReceipt.md) |  | [optional] 
**status** | **str** |  | 

## Example

```python
from myescapeplan.models.business_discovery_response import BusinessDiscoveryResponse

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessDiscoveryResponse from a JSON string
business_discovery_response_instance = BusinessDiscoveryResponse.from_json(json)
# print the JSON string representation of the object
print(BusinessDiscoveryResponse.to_json())

# convert the object into a dict
business_discovery_response_dict = business_discovery_response_instance.to_dict()
# create an instance of BusinessDiscoveryResponse from a dict
business_discovery_response_from_dict = BusinessDiscoveryResponse.from_dict(business_discovery_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


