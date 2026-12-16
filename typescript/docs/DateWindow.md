
# DateWindow

One authored flexible calendar window.  A legal candidate trip must fit wholly inside one positive DateWindow. Optional preferred endpoints are ranking hints only and never widen legality.

## Properties

Name | Type
------------ | -------------
`endDate` | Date
`preferredEndDate` | Date
`preferredStartDate` | Date
`startDate` | Date

## Example

```typescript
import type { DateWindow } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "endDate": null,
  "preferredEndDate": null,
  "preferredStartDate": null,
  "startDate": null,
} satisfies DateWindow

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as DateWindow
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


