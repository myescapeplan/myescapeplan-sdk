
# VerifiedBudgetObservation

Date-specific verified budget verdict; no supplier amount or economics.

## Properties

Name | Type
------------ | -------------
`component` | string
`currency` | string
`effectiveCeiling` | number
`maximum` | number
`nights` | number
`partyTotal` | number
`scope` | string
`status` | string

## Example

```typescript
import type { VerifiedBudgetObservation } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "component": null,
  "currency": null,
  "effectiveCeiling": null,
  "maximum": null,
  "nights": null,
  "partyTotal": null,
  "scope": null,
  "status": null,
} satisfies VerifiedBudgetObservation

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as VerifiedBudgetObservation
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


