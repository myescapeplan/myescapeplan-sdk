# ConstraintEvaluation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authoritative_invalidation** | **bool** |  | [optional] [default to False]
**budget** | [**DiscoveryBudgetReceipt**](DiscoveryBudgetReceipt.md) |  | [optional] 
**code** | **str** |  | 
**constraint_id** | **str** |  | 
**dimension** | **str** |  | 
**direction** | **str** |  | [optional] 
**exact_party_total** | **int** |  | [optional] 
**experiential** | **bool** |  | [optional] [default to False]
**nonstop_required** | **bool** |  | [optional] [default to False]
**observed_nights** | **int** |  | [optional] 
**operator** | **str** |  | [optional] 
**relax_policy** | **str** |  | [optional] [default to 'UNKNOWN']
**relaxation_applied** | **bool** |  | [optional] [default to False]
**requested_label** | **str** |  | [optional] 
**requested_nights** | **int** |  | [optional] 
**revision** | **int** |  | [optional] [default to 0]
**source** | **str** |  | 
**stage** | **str** |  | [optional] [default to 'discovery']
**status** | **str** |  | 

## Example

```python
from myescapeplan.models.constraint_evaluation import ConstraintEvaluation

# TODO update the JSON string below
json = "{}"
# create an instance of ConstraintEvaluation from a JSON string
constraint_evaluation_instance = ConstraintEvaluation.from_json(json)
# print the JSON string representation of the object
print(ConstraintEvaluation.to_json())

# convert the object into a dict
constraint_evaluation_dict = constraint_evaluation_instance.to_dict()
# create an instance of ConstraintEvaluation from a dict
constraint_evaluation_from_dict = ConstraintEvaluation.from_dict(constraint_evaluation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


