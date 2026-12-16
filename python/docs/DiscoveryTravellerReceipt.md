# DiscoveryTravellerReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adult_ages** | **List[int]** |  | [optional] [default to []]
**adults** | [**DiscoveryCountReceipt**](DiscoveryCountReceipt.md) |  | [optional] 
**child_ages** | **List[int]** |  | [optional] [default to []]
**children** | [**DiscoveryCountReceipt**](DiscoveryCountReceipt.md) |  | [optional] 
**complete** | **bool** |  | 
**exact_adults** | **int** |  | [optional] 
**exact_children** | **int** |  | [optional] 
**exact_total** | **int** |  | [optional] 
**requires_confirmation** | **bool** |  | [optional] [default to False]
**total** | [**DiscoveryCountReceipt**](DiscoveryCountReceipt.md) |  | [optional] 
**unresolved_fields** | **List[str]** |  | [optional] [default to []]

## Example

```python
from myescapeplan.models.discovery_traveller_receipt import DiscoveryTravellerReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryTravellerReceipt from a JSON string
discovery_traveller_receipt_instance = DiscoveryTravellerReceipt.from_json(json)
# print the JSON string representation of the object
print(DiscoveryTravellerReceipt.to_json())

# convert the object into a dict
discovery_traveller_receipt_dict = discovery_traveller_receipt_instance.to_dict()
# create an instance of DiscoveryTravellerReceipt from a dict
discovery_traveller_receipt_from_dict = DiscoveryTravellerReceipt.from_dict(discovery_traveller_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


