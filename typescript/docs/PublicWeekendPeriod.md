
# PublicWeekendPeriod


## Properties

Name | Type
------------ | -------------
`kind` | string
`offsetWeeks` | number
`shape` | [WeekendShape](WeekendShape.md)

## Example

```typescript
import type { PublicWeekendPeriod } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "kind": null,
  "offsetWeeks": null,
  "shape": null,
} satisfies PublicWeekendPeriod

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as PublicWeekendPeriod
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


