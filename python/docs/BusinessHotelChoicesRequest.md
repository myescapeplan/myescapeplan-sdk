# BusinessHotelChoicesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**date_option_id** | **str** |  | 
**opportunity_id** | **str** |  | 

## Example

```python
from myescapeplan.models.business_hotel_choices_request import BusinessHotelChoicesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BusinessHotelChoicesRequest from a JSON string
business_hotel_choices_request_instance = BusinessHotelChoicesRequest.from_json(json)
# print the JSON string representation of the object
print(BusinessHotelChoicesRequest.to_json())

# convert the object into a dict
business_hotel_choices_request_dict = business_hotel_choices_request_instance.to_dict()
# create an instance of BusinessHotelChoicesRequest from a dict
business_hotel_choices_request_from_dict = BusinessHotelChoicesRequest.from_dict(business_hotel_choices_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


