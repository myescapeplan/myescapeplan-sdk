# DiscoveryBudgetReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**component** | **str** |  | 
**currency** | **str** |  | [optional] 
**min_amount** | **float** |  | [optional] 
**qualifier** | **str** |  | [optional] 
**room_count** | **int** |  | [optional] 
**scope** | **str** |  | [optional] 
**unit** | **str** |  | [optional] 

## Example

```python
from myescapeplan.models.discovery_budget_receipt import DiscoveryBudgetReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryBudgetReceipt from a JSON string
discovery_budget_receipt_instance = DiscoveryBudgetReceipt.from_json(json)
# print the JSON string representation of the object
print(DiscoveryBudgetReceipt.to_json())

# convert the object into a dict
discovery_budget_receipt_dict = discovery_budget_receipt_instance.to_dict()
# create an instance of DiscoveryBudgetReceipt from a dict
discovery_budget_receipt_from_dict = DiscoveryBudgetReceipt.from_dict(discovery_budget_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


