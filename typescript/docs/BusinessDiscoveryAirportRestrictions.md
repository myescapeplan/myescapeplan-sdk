
# BusinessDiscoveryAirportRestrictions


## Properties

Name | Type
------------ | -------------
`arrivalAllowlist` | Array&lt;string&gt;
`departureAllowlist` | Array&lt;string&gt;
`effectiveDestinationAirportIataCodes` | Array&lt;string&gt;
`effectiveOriginAirportIataCodes` | Array&lt;string&gt;
`excludedDepartureAirportIataCodes` | Array&lt;string&gt;
`perDestination` | [Array&lt;DiscoveryAirportDestinationRestriction&gt;](DiscoveryAirportDestinationRestriction.md)
`preferredOriginAirportIataCodes` | Array&lt;string&gt;
`requestedDestinationAirportIataCodes` | Array&lt;string&gt;
`requestedOriginAirportIataCodes` | Array&lt;string&gt;
`restrictionScope` | string
`unresolvedSelectedAirportIataCodes` | Array&lt;string&gt;

## Example

```typescript
import type { BusinessDiscoveryAirportRestrictions } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "arrivalAllowlist": null,
  "departureAllowlist": null,
  "effectiveDestinationAirportIataCodes": null,
  "effectiveOriginAirportIataCodes": null,
  "excludedDepartureAirportIataCodes": null,
  "perDestination": null,
  "preferredOriginAirportIataCodes": null,
  "requestedDestinationAirportIataCodes": null,
  "requestedOriginAirportIataCodes": null,
  "restrictionScope": null,
  "unresolvedSelectedAirportIataCodes": null,
} satisfies BusinessDiscoveryAirportRestrictions

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BusinessDiscoveryAirportRestrictions
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


