# BusinessDiscoveryConstraintReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_status** | **str** |  | [optional] [default to 'unknown']
**constraint_type** | **str** |  | 
**dimension** | **str** |  | 
**direction** | **str** |  | [optional] 
**enforcement_classification** | **str** |  | [optional] 
**operator** | **str** |  | [optional] 
**relax_policy** | **str** |  | 
**strict_until_relaxed** | **bool** |  | [optional] [default to False]
**value** | **object** |  | 
**verification_status** | **str** |  | [optional] [default to 'not_verified']

## Example

```python
from myescapeplan.models.business_discovery_constraint_receipt import BusinessDiscoveryConstraintReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessDiscoveryConstraintReceipt from a JSON string
business_discovery_constraint_receipt_instance = BusinessDiscoveryConstraintReceipt.from_json(json)
# print the JSON string representation of the object
print(BusinessDiscoveryConstraintReceipt.to_json())

# convert the object into a dict
business_discovery_constraint_receipt_dict = business_discovery_constraint_receipt_instance.to_dict()
# create an instance of BusinessDiscoveryConstraintReceipt from a dict
business_discovery_constraint_receipt_from_dict = BusinessDiscoveryConstraintReceipt.from_dict(business_discovery_constraint_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


