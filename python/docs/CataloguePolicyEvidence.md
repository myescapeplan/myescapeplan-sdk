# CataloguePolicyEvidence


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bookable** | **bool** |  | [optional] [default to False]
**fingerprint** | **str** |  | 
**live_supplier_verified** | **bool** |  | [optional] [default to False]
**policy_id** | **str** |  | 
**revision** | **int** |  | 
**scope** | **str** |  | [optional] [default to 'request_scoped']

## Example

```python
from myescapeplan.models.catalogue_policy_evidence import CataloguePolicyEvidence

# TODO update the JSON string below
json = "{}"
# create an instance of CataloguePolicyEvidence from a JSON string
catalogue_policy_evidence_instance = CataloguePolicyEvidence.from_json(json)
# print the JSON string representation of the object
print(CataloguePolicyEvidence.to_json())

# convert the object into a dict
catalogue_policy_evidence_dict = catalogue_policy_evidence_instance.to_dict()
# create an instance of CataloguePolicyEvidence from a dict
catalogue_policy_evidence_from_dict = CataloguePolicyEvidence.from_dict(catalogue_policy_evidence_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


