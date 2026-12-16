
# DurationConstraint

Canonical stay-length authority plus authorship provenance.  This object says what is legal/preferred. It deliberately does not choose which durations the planner should enumerate.

## Properties

Name | Type
------------ | -------------
`allowedDays` | Array&lt;number&gt;
`authored` | boolean
`maxDays` | number
`minDays` | number
`preferredDays` | number

## Example

```typescript
import type { DurationConstraint } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "allowedDays": null,
  "authored": null,
  "maxDays": null,
  "minDays": null,
  "preferredDays": null,
} satisfies DurationConstraint

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as DurationConstraint
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


