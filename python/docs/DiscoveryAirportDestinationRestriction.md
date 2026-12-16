# DiscoveryAirportDestinationRestriction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**airport_iata_codes** | **List[str]** |  | [optional] 
**destination_id** | **UUID** |  | 

## Example

```python
from myescapeplan.models.discovery_airport_destination_restriction import DiscoveryAirportDestinationRestriction

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryAirportDestinationRestriction from a JSON string
discovery_airport_destination_restriction_instance = DiscoveryAirportDestinationRestriction.from_json(json)
# print the JSON string representation of the object
print(DiscoveryAirportDestinationRestriction.to_json())

# convert the object into a dict
discovery_airport_destination_restriction_dict = discovery_airport_destination_restriction_instance.to_dict()
# create an instance of DiscoveryAirportDestinationRestriction from a dict
discovery_airport_destination_restriction_from_dict = DiscoveryAirportDestinationRestriction.from_dict(discovery_airport_destination_restriction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


