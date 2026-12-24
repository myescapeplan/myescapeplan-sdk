# DirectionalDestinationScope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**direction** | **str** |  | 
**place_id** | **str** |  | 

## Example

```python
from myescapeplan.models.directional_destination_scope import DirectionalDestinationScope

# TODO update the JSON string below
json = "{}"
# create an instance of DirectionalDestinationScope from a JSON string
directional_destination_scope_instance = DirectionalDestinationScope.from_json(json)
# print the JSON string representation of the object
print(DirectionalDestinationScope.to_json())

# convert the object into a dict
directional_destination_scope_dict = directional_destination_scope_instance.to_dict()
# create an instance of DirectionalDestinationScope from a dict
directional_destination_scope_from_dict = DirectionalDestinationScope.from_dict(directional_destination_scope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


