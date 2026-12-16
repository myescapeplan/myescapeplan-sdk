
# SchoolBreakSelection

Use only when the traveller\'s school follows this published calendar.

## Properties

Name | Type
------------ | -------------
`calendarRevision` | string
`jurisdiction` | string
`term` | string

## Example

```typescript
import type { SchoolBreakSelection } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "calendarRevision": null,
  "jurisdiction": null,
  "term": null,
} satisfies SchoolBreakSelection

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as SchoolBreakSelection
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


