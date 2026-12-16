
# CataloguePolicyEvidence


## Properties

Name | Type
------------ | -------------
`bookable` | boolean
`fingerprint` | string
`liveSupplierVerified` | boolean
`policyId` | string
`revision` | number
`scope` | string

## Example

```typescript
import type { CataloguePolicyEvidence } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "bookable": null,
  "fingerprint": null,
  "liveSupplierVerified": null,
  "policyId": null,
  "revision": null,
  "scope": null,
} satisfies CataloguePolicyEvidence

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as CataloguePolicyEvidence
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


