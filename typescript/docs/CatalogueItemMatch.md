
# CatalogueItemMatch


## Properties

Name | Type
------------ | -------------
`matchBasis` | string
`priorityTier` | number
`reasonCodes` | Array&lt;string&gt;
`ref` | [CatalogueRef](CatalogueRef.md)

## Example

```typescript
import type { CatalogueItemMatch } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "matchBasis": null,
  "priorityTier": null,
  "reasonCodes": null,
  "ref": null,
} satisfies CatalogueItemMatch

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as CatalogueItemMatch
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


