
# BusinessConstraintEvaluation


## Properties

Name | Type
------------ | -------------
`dimension` | string
`direction` | string
`experiential` | boolean
`nonstopRequired` | boolean
`observedNights` | number
`operator` | string
`relaxPolicy` | string
`relaxationApplied` | boolean
`requestedLabel` | string
`requestedNights` | number
`source` | string
`stage` | string
`status` | string

## Example

```typescript
import type { BusinessConstraintEvaluation } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "dimension": null,
  "direction": null,
  "experiential": null,
  "nonstopRequired": null,
  "observedNights": null,
  "operator": null,
  "relaxPolicy": null,
  "relaxationApplied": null,
  "requestedLabel": null,
  "requestedNights": null,
  "source": null,
  "stage": null,
  "status": null,
} satisfies BusinessConstraintEvaluation

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BusinessConstraintEvaluation
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


