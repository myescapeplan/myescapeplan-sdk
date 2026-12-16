
# BusinessDiscoveryNegativeConstraintReceipt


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
`strength` | string
`strictUntilRelaxed` | boolean
`value` | any
`verificationStatus` | string

## Example

```typescript
import type { BusinessDiscoveryNegativeConstraintReceipt } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "applicationStatus": null,
  "constraintType": null,
  "dimension": null,
  "direction": null,
  "enforcementClassification": null,
  "operator": null,
  "relaxPolicy": null,
  "strength": null,
  "strictUntilRelaxed": null,
  "value": null,
  "verificationStatus": null,
} satisfies BusinessDiscoveryNegativeConstraintReceipt

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BusinessDiscoveryNegativeConstraintReceipt
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


