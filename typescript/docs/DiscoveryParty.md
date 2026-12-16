
# DiscoveryParty

Supply scalar counts or authority, never both. Do not fill in missing counts when supplying authority.

## Properties

Name | Type
------------ | -------------
`adults` | number
`authority` | [StructuredTravellerInput](StructuredTravellerInput.md)
`children` | number

## Example

```typescript
import type { DiscoveryParty } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "adults": null,
  "authority": null,
  "children": null,
} satisfies DiscoveryParty

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as DiscoveryParty
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


