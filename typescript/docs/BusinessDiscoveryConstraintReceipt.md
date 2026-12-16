
# BusinessDiscoveryConstraintReceipt


## Properties

Name | Type
------------ | -------------
`applicationStatus` | string
`constraintType` | string
`dimension` | string
`direction` | string
`enforcementClassification` | string
`operator` | string
`relaxPolicy` | string
`strictUntilRelaxed` | boolean
`value` | any
`verificationStatus` | string

## Example

```typescript
import type { BusinessDiscoveryConstraintReceipt } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "applicationStatus": null,
  "constraintType": null,
  "dimension": null,
  "direction": null,
  "enforcementClassification": null,
  "operator": null,
  "relaxPolicy": null,
  "strictUntilRelaxed": null,
  "value": null,
  "verificationStatus": null,
} satisfies BusinessDiscoveryConstraintReceipt

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BusinessDiscoveryConstraintReceipt
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


