
# CalendarControlPeriod


## Properties

Name | Type
------------ | -------------
`anchor` | string
`count` | number
`kind` | string
`offset` | number
`unit` | string
`offsetWeeks` | number
`shape` | [WeekendShape](WeekendShape.md)

## Example

```typescript
import type { CalendarControlPeriod } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "anchor": null,
  "count": null,
  "kind": null,
  "offset": null,
  "unit": null,
  "offsetWeeks": null,
  "shape": null,
} satisfies CalendarControlPeriod

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as CalendarControlPeriod
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


