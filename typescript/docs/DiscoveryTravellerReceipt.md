
# DiscoveryTravellerReceipt


## Properties

Name | Type
------------ | -------------
`adultAges` | Array&lt;number&gt;
`adults` | [DiscoveryCountReceipt](DiscoveryCountReceipt.md)
`childAges` | Array&lt;number&gt;
`children` | [DiscoveryCountReceipt](DiscoveryCountReceipt.md)
`complete` | boolean
`exactAdults` | number
`exactChildren` | number
`exactTotal` | number
`requiresConfirmation` | boolean
`total` | [DiscoveryCountReceipt](DiscoveryCountReceipt.md)
`unresolvedFields` | Array&lt;string&gt;

## Example

```typescript
import type { DiscoveryTravellerReceipt } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "adultAges": null,
  "adults": null,
  "childAges": null,
  "children": null,
  "complete": null,
  "exactAdults": null,
  "exactChildren": null,
  "exactTotal": null,
  "requiresConfirmation": null,
  "total": null,
  "unresolvedFields": null,
} satisfies DiscoveryTravellerReceipt

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as DiscoveryTravellerReceipt
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


