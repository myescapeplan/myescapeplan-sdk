
# StructuredTravellerInput

Explicit transport-authored party; never accept model evidence from a client.

## Properties

Name | Type
------------ | -------------
`adultAges` | Array&lt;number&gt;
`adults` | [StructuredCountInput](StructuredCountInput.md)
`childAges` | Array&lt;number&gt;
`children` | [StructuredCountInput](StructuredCountInput.md)
`complete` | boolean
`total` | [StructuredCountInput](StructuredCountInput.md)

## Example

```typescript
import type { StructuredTravellerInput } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "adultAges": null,
  "adults": null,
  "childAges": null,
  "children": null,
  "complete": null,
  "total": null,
} satisfies StructuredTravellerInput

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as StructuredTravellerInput
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


