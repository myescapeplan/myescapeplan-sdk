# PublicProductAction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** |  | 
**label** | **str** |  | 
**route_id** | **str** |  | 

## Example

```python
from myescapeplan.models.public_product_action import PublicProductAction

# TODO update the JSON string below
json = "{}"
# create an instance of PublicProductAction from a JSON string
public_product_action_instance = PublicProductAction.from_json(json)
# print the JSON string representation of the object
print(PublicProductAction.to_json())

# convert the object into a dict
public_product_action_dict = public_product_action_instance.to_dict()
# create an instance of PublicProductAction from a dict
public_product_action_from_dict = PublicProductAction.from_dict(public_product_action_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


