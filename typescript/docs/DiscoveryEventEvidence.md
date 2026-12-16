
# DiscoveryEventEvidence


## Properties

Name | Type
------------ | -------------
`choices` | [Array&lt;DiscoveryEventChoice&gt;](DiscoveryEventChoice.md)
`status` | string
`unresolvedRequiredEvents` | Array&lt;string&gt;

## Example

```typescript
import type { DiscoveryEventEvidence } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "choices": null,
  "status": null,
  "unresolvedRequiredEvents": null,
} satisfies DiscoveryEventEvidence

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as DiscoveryEventEvidence
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


