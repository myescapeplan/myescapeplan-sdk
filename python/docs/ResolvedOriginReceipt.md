# ResolvedOriginReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**country_code** | **str** |  | [optional] 
**display_name** | **str** |  | 
**lat** | **float** |  | [optional] 
**lon** | **float** |  | [optional] 
**operational_airport_iata_codes** | **List[str]** |  | [optional] 
**place_id** | **UUID** |  | [optional] 
**place_type** | **str** |  | [optional] 
**preferred_airport_iata_codes** | **List[str]** |  | [optional] 
**source** | **str** |  | [optional] [default to 'unspecified']
**status** | **str** |  | 

## Example

```python
from myescapeplan.models.resolved_origin_receipt import ResolvedOriginReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of ResolvedOriginReceipt from a JSON string
resolved_origin_receipt_instance = ResolvedOriginReceipt.from_json(json)
# print the JSON string representation of the object
print(ResolvedOriginReceipt.to_json())

# convert the object into a dict
resolved_origin_receipt_dict = resolved_origin_receipt_instance.to_dict()
# create an instance of ResolvedOriginReceipt from a dict
resolved_origin_receipt_from_dict = ResolvedOriginReceipt.from_dict(resolved_origin_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


