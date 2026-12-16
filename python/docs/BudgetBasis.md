# BudgetBasis

Authored monetary basis; interpretation is owned by the producer.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**component** | **str** |  | 
**room_count** | **int** |  | [optional] 
**scope** | **str** |  | 
**unit** | **str** |  | 

## Example

```python
from myescapeplan.models.budget_basis import BudgetBasis

# TODO update the JSON string below
json = "{}"
# create an instance of BudgetBasis from a JSON string
budget_basis_instance = BudgetBasis.from_json(json)
# print the JSON string representation of the object
print(BudgetBasis.to_json())

# convert the object into a dict
budget_basis_dict = budget_basis_instance.to_dict()
# create an instance of BudgetBasis from a dict
budget_basis_from_dict = BudgetBasis.from_dict(budget_basis_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


