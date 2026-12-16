
# BusinessDiscoveryOpportunity


## Properties

Name | Type
------------ | -------------
`dateOptions` | [Array&lt;BusinessDiscoveryDateOption&gt;](BusinessDiscoveryDateOption.md)
`destination` | [DiscoveryDestination](DiscoveryDestination.md)
`destinationAirportIataCodes` | Array&lt;string&gt;
`effectiveCategories` | Array&lt;string&gt;
`fit` | [DiscoveryFit](DiscoveryFit.md)
`operationalDestinationAirportIataCodes` | Array&lt;string&gt;
`opportunityId` | string
`originAirportIataCodes` | Array&lt;string&gt;
`providerEffectiveDestinationAirportIataCodes` | Array&lt;string&gt;
`providerRestrictionConsistencyStatus` | string
`rank` | number
`reasons` | Array&lt;string&gt;
`requiredDestinationAirportIataCodes` | Array&lt;string&gt;
`searchInputsAvailable` | [DiscoverySearchInputsAvailable](DiscoverySearchInputsAvailable.md)
`tags` | Array&lt;string&gt;
`verificationStatus` | string

## Example

```typescript
import type { BusinessDiscoveryOpportunity } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "dateOptions": null,
  "destination": null,
  "destinationAirportIataCodes": null,
  "effectiveCategories": null,
  "fit": null,
  "operationalDestinationAirportIataCodes": null,
  "opportunityId": null,
  "originAirportIataCodes": null,
  "providerEffectiveDestinationAirportIataCodes": null,
  "providerRestrictionConsistencyStatus": null,
  "rank": null,
  "reasons": null,
  "requiredDestinationAirportIataCodes": null,
  "searchInputsAvailable": null,
  "tags": null,
  "verificationStatus": null,
} satisfies BusinessDiscoveryOpportunity

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BusinessDiscoveryOpportunity
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


