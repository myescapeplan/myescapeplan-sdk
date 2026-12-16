# VerifiedBudgetObservation

Date-specific verified budget verdict; no supplier amount or economics.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**component** | **str** |  | 
**currency** | **str** |  | 
**effective_ceiling** | **float** |  | 
**maximum** | **float** |  | 
**nights** | **int** |  | 
**party_total** | **int** |  | 
**scope** | **str** |  | 
**status** | **str** |  | 

## Example

```python
from myescapeplan.models.verified_budget_observation import VerifiedBudgetObservation

# TODO update the JSON string below
json = "{}"
# create an instance of VerifiedBudgetObservation from a JSON string
verified_budget_observation_instance = VerifiedBudgetObservation.from_json(json)
# print the JSON string representation of the object
print(VerifiedBudgetObservation.to_json())

# convert the object into a dict
verified_budget_observation_dict = verified_budget_observation_instance.to_dict()
# create an instance of VerifiedBudgetObservation from a dict
verified_budget_observation_from_dict = VerifiedBudgetObservation.from_dict(verified_budget_observation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


