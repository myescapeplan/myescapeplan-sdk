
# DiscoveryDestinationScopeReceipt

Canonical trip geography, not the suggestions returned by the planner.

## Properties

Name | Type
------------ | -------------
`destinationTerms` | Array&lt;string&gt;
`directionalScopes` | [Array&lt;DirectionalDestinationScope&gt;](DirectionalDestinationScope.md)
`kind` | string
`requiredDestinations` | [Array&lt;DiscoveryRequiredDestination&gt;](DiscoveryRequiredDestination.md)
`unresolvedDestinationIds` | Array&lt;string&gt;

## Example

```typescript
import type { DiscoveryDestinationScopeReceipt } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "destinationTerms": null,
  "directionalScopes": null,
  "kind": null,
  "requiredDestinations": null,
  "unresolvedDestinationIds": null,
} satisfies DiscoveryDestinationScopeReceipt

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as DiscoveryDestinationScopeReceipt
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


