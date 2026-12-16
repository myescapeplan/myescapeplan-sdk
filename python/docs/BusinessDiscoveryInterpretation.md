# BusinessDiscoveryInterpretation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adults** | **int** | Legacy execution/display count; not authored traveller authority. | [optional] [default to 1]
**airport_restrictions** | [**BusinessDiscoveryAirportRestrictions**](BusinessDiscoveryAirportRestrictions.md) |  | [optional] 
**authority_status** | **str** |  | [optional] [default to 'partial']
**budget_amount** | [**BudgetAmount**](BudgetAmount.md) |  | [optional] 
**budget_authority** | [**DiscoveryBudgetReceipt**](DiscoveryBudgetReceipt.md) |  | [optional] 
**budget_component** | **str** |  | [optional] 
**budget_currency** | **str** |  | [optional] 
**budget_min_amount** | [**BudgetMinAmount**](BudgetMinAmount.md) |  | [optional] 
**budget_scope** | **str** |  | [optional] 
**budget_tier** | **str** |  | [optional] 
**categories** | **List[str]** |  | [optional] 
**children** | **int** | Legacy execution/display count; not authored traveller authority. | [optional] [default to 0]
**constraints** | [**List[BusinessDiscoveryConstraintReceipt]**](BusinessDiscoveryConstraintReceipt.md) |  | [optional] 
**date_authority** | [**DiscoveryDateAuthority**](DiscoveryDateAuthority.md) |  | [optional] 
**date_mode** | **str** |  | [optional] 
**date_text** | **str** |  | [optional] 
**destination_scope** | [**DiscoveryDestinationScopeReceipt**](DiscoveryDestinationScopeReceipt.md) |  | [optional] 
**duration_nights** | **int** |  | [optional] 
**end_date** | **str** |  | [optional] 
**event_evidence** | [**DiscoveryEventEvidence**](DiscoveryEventEvidence.md) |  | [optional] 
**exclusions** | [**List[BusinessDiscoveryNegativeConstraintReceipt]**](BusinessDiscoveryNegativeConstraintReceipt.md) |  | [optional] 
**interpretation_health** | [**InterpretationHealth**](InterpretationHealth.md) |  | [optional] 
**locale** | **str** |  | [optional] 
**origin** | **str** |  | [optional] 
**query_language** | **str** |  | [optional] 
**start_date** | **str** |  | [optional] 
**title** | **str** |  | 
**traveller_authority** | [**DiscoveryTravellerReceipt**](DiscoveryTravellerReceipt.md) |  | [optional] 
**warnings** | **List[str]** |  | [optional] 

## Example

```python
from myescapeplan.models.business_discovery_interpretation import BusinessDiscoveryInterpretation

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessDiscoveryInterpretation from a JSON string
business_discovery_interpretation_instance = BusinessDiscoveryInterpretation.from_json(json)
# print the JSON string representation of the object
print(BusinessDiscoveryInterpretation.to_json())

# convert the object into a dict
business_discovery_interpretation_dict = business_discovery_interpretation_instance.to_dict()
# create an instance of BusinessDiscoveryInterpretation from a dict
business_discovery_interpretation_from_dict = BusinessDiscoveryInterpretation.from_dict(business_discovery_interpretation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


