# BusinessConstraintEvaluation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dimension** | **str** |  | 
**direction** | **str** |  | [optional] 
**experiential** | **bool** |  | [optional] [default to False]
**nonstop_required** | **bool** |  | [optional] [default to False]
**observed_nights** | **int** |  | [optional] 
**operator** | **str** |  | [optional] 
**relax_policy** | **str** |  | [optional] [default to 'UNKNOWN']
**relaxation_applied** | **bool** |  | [optional] [default to False]
**requested_label** | **str** |  | [optional] 
**requested_nights** | **int** |  | [optional] 
**source** | **str** |  | 
**stage** | **str** |  | [optional] [default to 'discovery']
**status** | **str** |  | 

## Example

```python
from myescapeplan.models.business_constraint_evaluation import BusinessConstraintEvaluation

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessConstraintEvaluation from a JSON string
business_constraint_evaluation_instance = BusinessConstraintEvaluation.from_json(json)
# print the JSON string representation of the object
print(BusinessConstraintEvaluation.to_json())

# convert the object into a dict
business_constraint_evaluation_dict = business_constraint_evaluation_instance.to_dict()
# create an instance of BusinessConstraintEvaluation from a dict
business_constraint_evaluation_from_dict = BusinessConstraintEvaluation.from_dict(business_constraint_evaluation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


