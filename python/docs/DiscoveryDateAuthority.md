# DiscoveryDateAuthority

Read-only projection of TripDateConstraint, not selectable trip dates.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**calendar_shape** | **str** |  | [optional] 
**date_windows** | [**List[DateWindow]**](DateWindow.md) |  | [optional] 
**duration** | [**DurationConstraint**](DurationConstraint.md) |  | [optional] 
**end** | [**DateBound**](DateBound.md) |  | [optional] 
**exact_date_ranges** | [**List[ExactDateRange]**](ExactDateRange.md) |  | [optional] 
**excluded_windows** | [**List[DateWindow]**](DateWindow.md) |  | [optional] 
**holiday_avoidance** | [**HolidayAvoidance**](HolidayAvoidance.md) |  | [optional] 
**start** | [**DateBound**](DateBound.md) |  | [optional] 
**weekly_pattern** | [**WeeklyDatePattern**](WeeklyDatePattern.md) |  | [optional] 

## Example

```python
from myescapeplan.models.discovery_date_authority import DiscoveryDateAuthority

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryDateAuthority from a JSON string
discovery_date_authority_instance = DiscoveryDateAuthority.from_json(json)
# print the JSON string representation of the object
print(DiscoveryDateAuthority.to_json())

# convert the object into a dict
discovery_date_authority_dict = discovery_date_authority_instance.to_dict()
# create an instance of DiscoveryDateAuthority from a dict
discovery_date_authority_from_dict = DiscoveryDateAuthority.from_dict(discovery_date_authority_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


