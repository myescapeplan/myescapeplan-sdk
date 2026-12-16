# BusinessDiscoveryAirportRestrictions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**arrival_allowlist** | **List[str]** |  | [optional] 
**departure_allowlist** | **List[str]** |  | [optional] 
**effective_destination_airport_iata_codes** | **List[str]** |  | [optional] 
**effective_origin_airport_iata_codes** | **List[str]** |  | [optional] 
**excluded_departure_airport_iata_codes** | **List[str]** |  | [optional] 
**per_destination** | [**List[DiscoveryAirportDestinationRestriction]**](DiscoveryAirportDestinationRestriction.md) |  | [optional] 
**preferred_origin_airport_iata_codes** | **List[str]** |  | [optional] 
**requested_destination_airport_iata_codes** | **List[str]** |  | [optional] 
**requested_origin_airport_iata_codes** | **List[str]** |  | [optional] 
**restriction_scope** | **str** |  | [optional] [default to 'unknown']
**unresolved_selected_airport_iata_codes** | **List[str]** |  | [optional] 

## Example

```python
from myescapeplan.models.business_discovery_airport_restrictions import BusinessDiscoveryAirportRestrictions

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessDiscoveryAirportRestrictions from a JSON string
business_discovery_airport_restrictions_instance = BusinessDiscoveryAirportRestrictions.from_json(json)
# print the JSON string representation of the object
print(BusinessDiscoveryAirportRestrictions.to_json())

# convert the object into a dict
business_discovery_airport_restrictions_dict = business_discovery_airport_restrictions_instance.to_dict()
# create an instance of BusinessDiscoveryAirportRestrictions from a dict
business_discovery_airport_restrictions_from_dict = BusinessDiscoveryAirportRestrictions.from_dict(business_discovery_airport_restrictions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


