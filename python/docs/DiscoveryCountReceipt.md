# DiscoveryCountReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** |  | 
**source** | **str** |  | 
**values** | **List[int]** |  | 

## Example

```python
from myescapeplan.models.discovery_count_receipt import DiscoveryCountReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryCountReceipt from a JSON string
discovery_count_receipt_instance = DiscoveryCountReceipt.from_json(json)
# print the JSON string representation of the object
print(DiscoveryCountReceipt.to_json())

# convert the object into a dict
discovery_count_receipt_dict = discovery_count_receipt_instance.to_dict()
# create an instance of DiscoveryCountReceipt from a dict
discovery_count_receipt_from_dict = DiscoveryCountReceipt.from_dict(discovery_count_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


