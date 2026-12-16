
# ConstraintEvaluation


## Properties

Name | Type
------------ | -------------
`authoritativeInvalidation` | boolean
`budget` | [DiscoveryBudgetReceipt](DiscoveryBudgetReceipt.md)
`code` | string
`constraintId` | string
`dimension` | string
`direction` | string
`exactPartyTotal` | number
`experiential` | boolean
`nonstopRequired` | boolean
`observedNights` | number
`operator` | string
`relaxPolicy` | string
`relaxationApplied` | boolean
`requestedLabel` | string
`requestedNights` | number
`revision` | number
`source` | string
`stage` | string
`status` | string

## Example

```typescript
import type { ConstraintEvaluation } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "authoritativeInvalidation": null,
  "budget": null,
  "code": null,
  "constraintId": null,
  "dimension": null,
  "direction": null,
  "exactPartyTotal": null,
  "experiential": null,
  "nonstopRequired": null,
  "observedNights": null,
  "operator": null,
  "relaxPolicy": null,
  "relaxationApplied": null,
  "requestedLabel": null,
  "requestedNights": null,
  "revision": null,
  "source": null,
  "stage": null,
  "status": null,
} satisfies ConstraintEvaluation

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ConstraintEvaluation
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


