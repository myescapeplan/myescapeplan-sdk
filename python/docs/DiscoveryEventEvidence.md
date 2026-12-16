# DiscoveryEventEvidence


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**choices** | [**List[DiscoveryEventChoice]**](DiscoveryEventChoice.md) |  | [optional] 
**status** | **str** |  | 
**unresolved_required_events** | **List[str]** |  | [optional] 

## Example

```python
from myescapeplan.models.discovery_event_evidence import DiscoveryEventEvidence

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryEventEvidence from a JSON string
discovery_event_evidence_instance = DiscoveryEventEvidence.from_json(json)
# print the JSON string representation of the object
print(DiscoveryEventEvidence.to_json())

# convert the object into a dict
discovery_event_evidence_dict = discovery_event_evidence_instance.to_dict()
# create an instance of DiscoveryEventEvidence from a dict
discovery_event_evidence_from_dict = DiscoveryEventEvidence.from_dict(discovery_event_evidence_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


