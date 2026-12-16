# BusinessTravellerDecisionEvidence


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authority_complete** | **bool** |  | [optional] [default to False]
**authority_present** | **bool** |  | [optional] [default to False]
**evaluations** | [**List[BusinessConstraintEvaluation]**](BusinessConstraintEvaluation.md) |  | [optional] [default to []]
**fit** | **str** |  | [optional] [default to 'unknown']

## Example

```python
from myescapeplan.models.business_traveller_decision_evidence import BusinessTravellerDecisionEvidence

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessTravellerDecisionEvidence from a JSON string
business_traveller_decision_evidence_instance = BusinessTravellerDecisionEvidence.from_json(json)
# print the JSON string representation of the object
print(BusinessTravellerDecisionEvidence.to_json())

# convert the object into a dict
business_traveller_decision_evidence_dict = business_traveller_decision_evidence_instance.to_dict()
# create an instance of BusinessTravellerDecisionEvidence from a dict
business_traveller_decision_evidence_from_dict = BusinessTravellerDecisionEvidence.from_dict(business_traveller_decision_evidence_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


