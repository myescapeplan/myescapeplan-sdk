# BusinessDiscoveryDateOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**date_option_id** | **str** |  | [optional] 
**date_type** | **str** |  | [optional] [default to 'unknown']
**decision_evidence** | [**BusinessTravellerDecisionEvidence**](BusinessTravellerDecisionEvidence.md) |  | [optional] 
**effective_categories** | **List[str]** |  | [optional] 
**end_date** | **date** |  | 
**nights** | **int** |  | 
**start_date** | **date** |  | 

## Example

```python
from myescapeplan.models.business_discovery_date_option import BusinessDiscoveryDateOption

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessDiscoveryDateOption from a JSON string
business_discovery_date_option_instance = BusinessDiscoveryDateOption.from_json(json)
# print the JSON string representation of the object
print(BusinessDiscoveryDateOption.to_json())

# convert the object into a dict
business_discovery_date_option_dict = business_discovery_date_option_instance.to_dict()
# create an instance of BusinessDiscoveryDateOption from a dict
business_discovery_date_option_from_dict = BusinessDiscoveryDateOption.from_dict(business_discovery_date_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


