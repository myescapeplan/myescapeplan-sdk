# TravellerDecisionEvidence


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authority_complete** | **bool** |  | [optional] [default to False]
**authority_present** | **bool** |  | [optional] [default to False]
**evaluations** | [**List[ConstraintEvaluation]**](ConstraintEvaluation.md) |  | [optional] [default to []]
**fit** | **str** |  | [optional] [default to 'unknown']
**version** | **int** |  | [optional] [default to 2]

## Example

```python
from myescapeplan.models.traveller_decision_evidence import TravellerDecisionEvidence

# TODO update the JSON string below
json = "{}"
# create an instance of TravellerDecisionEvidence from a JSON string
traveller_decision_evidence_instance = TravellerDecisionEvidence.from_json(json)
# print the JSON string representation of the object
print(TravellerDecisionEvidence.to_json())

# convert the object into a dict
traveller_decision_evidence_dict = traveller_decision_evidence_instance.to_dict()
# create an instance of TravellerDecisionEvidence from a dict
traveller_decision_evidence_from_dict = TravellerDecisionEvidence.from_dict(traveller_decision_evidence_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


