
# DiscoveryDateAuthority

Read-only projection of TripDateConstraint, not selectable trip dates.

## Properties

Name | Type
------------ | -------------
`calendarShape` | string
`dateWindows` | [Array&lt;DateWindow&gt;](DateWindow.md)
`duration` | [DurationConstraint](DurationConstraint.md)
`end` | [DateBound](DateBound.md)
`exactDateRanges` | [Array&lt;ExactDateRange&gt;](ExactDateRange.md)
`excludedWindows` | [Array&lt;DateWindow&gt;](DateWindow.md)
`holidayAvoidance` | [HolidayAvoidance](HolidayAvoidance.md)
`start` | [DateBound](DateBound.md)
`weeklyPattern` | [WeeklyDatePattern](WeeklyDatePattern.md)

## Example

```typescript
import type { DiscoveryDateAuthority } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "calendarShape": null,
  "dateWindows": null,
  "duration": null,
  "end": null,
  "exactDateRanges": null,
  "excludedWindows": null,
  "holidayAvoidance": null,
  "start": null,
  "weeklyPattern": null,
} satisfies DiscoveryDateAuthority

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as DiscoveryDateAuthority
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


