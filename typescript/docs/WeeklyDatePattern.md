
# WeeklyDatePattern


## Properties

Name | Type
------------ | -------------
`durationDays` | number
`endWeekday` | number
`recurrence` | string
`semanticLabel` | string
`startWeekday` | number

## Example

```typescript
import type { WeeklyDatePattern } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "durationDays": null,
  "endWeekday": null,
  "recurrence": null,
  "semanticLabel": null,
  "startWeekday": null,
} satisfies WeeklyDatePattern

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as WeeklyDatePattern
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


