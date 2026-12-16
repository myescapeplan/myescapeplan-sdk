# PublicRelativePeriod


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**anchor** | **str** |  | [optional] [default to 'calendar']
**count** | **int** |  | [optional] [default to 1]
**kind** | **str** |  | 
**offset** | **int** |  | [optional] [default to 0]
**unit** | **str** |  | 

## Example

```python
from myescapeplan.models.public_relative_period import PublicRelativePeriod

# TODO update the JSON string below
json = "{}"
# create an instance of PublicRelativePeriod from a JSON string
public_relative_period_instance = PublicRelativePeriod.from_json(json)
# print the JSON string representation of the object
print(PublicRelativePeriod.to_json())

# convert the object into a dict
public_relative_period_dict = public_relative_period_instance.to_dict()
# create an instance of PublicRelativePeriod from a dict
public_relative_period_from_dict = PublicRelativePeriod.from_dict(public_relative_period_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


