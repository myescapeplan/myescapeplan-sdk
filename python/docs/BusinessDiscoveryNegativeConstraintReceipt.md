# BusinessDiscoveryNegativeConstraintReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_status** | **str** |  | [optional] [default to 'unknown']
**constraint_type** | **str** |  | [optional] 
**dimension** | **str** |  | 
**direction** | **str** |  | 
**enforcement_classification** | **str** |  | [optional] 
**operator** | **str** |  | [optional] 
**relax_policy** | **str** |  | [optional] 
**strength** | **str** |  | 
**strict_until_relaxed** | **bool** |  | [optional] [default to False]
**value** | **object** |  | 
**verification_status** | **str** |  | [optional] [default to 'not_verified']

## Example

```python
from myescapeplan.models.business_discovery_negative_constraint_receipt import BusinessDiscoveryNegativeConstraintReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessDiscoveryNegativeConstraintReceipt from a JSON string
business_discovery_negative_constraint_receipt_instance = BusinessDiscoveryNegativeConstraintReceipt.from_json(json)
# print the JSON string representation of the object
print(BusinessDiscoveryNegativeConstraintReceipt.to_json())

# convert the object into a dict
business_discovery_negative_constraint_receipt_dict = business_discovery_negative_constraint_receipt_instance.to_dict()
# create an instance of BusinessDiscoveryNegativeConstraintReceipt from a dict
business_discovery_negative_constraint_receipt_from_dict = BusinessDiscoveryNegativeConstraintReceipt.from_dict(business_discovery_negative_constraint_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


