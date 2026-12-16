
# BudgetBasis

Authored monetary basis; interpretation is owned by the producer.

## Properties

Name | Type
------------ | -------------
`component` | string
`roomCount` | number
`scope` | string
`unit` | string

## Example

```typescript
import type { BudgetBasis } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "component": null,
  "roomCount": null,
  "scope": null,
  "unit": null,
} satisfies BudgetBasis

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BudgetBasis
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


