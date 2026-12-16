# BusinessDiscoveryOpportunity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**date_options** | [**List[BusinessDiscoveryDateOption]**](BusinessDiscoveryDateOption.md) |  | [optional] 
**destination** | [**DiscoveryDestination**](DiscoveryDestination.md) |  | 
**destination_airport_iata_codes** | **List[str]** |  | [optional] 
**effective_categories** | **List[str]** |  | [optional] 
**fit** | [**DiscoveryFit**](DiscoveryFit.md) |  | [optional] 
**operational_destination_airport_iata_codes** | **List[str]** |  | [optional] 
**opportunity_id** | **str** |  | 
**origin_airport_iata_codes** | **List[str]** |  | [optional] 
**provider_effective_destination_airport_iata_codes** | **List[str]** |  | [optional] 
**provider_restriction_consistency_status** | **str** |  | [optional] [default to 'unknown']
**rank** | **int** |  | 
**reasons** | **List[str]** |  | [optional] 
**required_destination_airport_iata_codes** | **List[str]** |  | [optional] 
**search_inputs_available** | [**DiscoverySearchInputsAvailable**](DiscoverySearchInputsAvailable.md) |  | [optional] 
**tags** | **List[str]** |  | [optional] 
**verification_status** | **str** |  | [optional] [default to 'not_verified']

## Example

```python
from myescapeplan.models.business_discovery_opportunity import BusinessDiscoveryOpportunity

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessDiscoveryOpportunity from a JSON string
business_discovery_opportunity_instance = BusinessDiscoveryOpportunity.from_json(json)
# print the JSON string representation of the object
print(BusinessDiscoveryOpportunity.to_json())

# convert the object into a dict
business_discovery_opportunity_dict = business_discovery_opportunity_instance.to_dict()
# create an instance of BusinessDiscoveryOpportunity from a dict
business_discovery_opportunity_from_dict = BusinessDiscoveryOpportunity.from_dict(business_discovery_opportunity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


