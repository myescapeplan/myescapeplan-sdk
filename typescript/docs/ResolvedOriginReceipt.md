
# ResolvedOriginReceipt


## Properties

Name | Type
------------ | -------------
`countryCode` | string
`displayName` | string
`lat` | number
`lon` | number
`operationalAirportIataCodes` | Array&lt;string&gt;
`placeId` | string
`placeType` | string
`preferredAirportIataCodes` | Array&lt;string&gt;
`source` | string
`status` | string

## Example

```typescript
import type { ResolvedOriginReceipt } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "countryCode": null,
  "displayName": null,
  "lat": null,
  "lon": null,
  "operationalAirportIataCodes": null,
  "placeId": null,
  "placeType": null,
  "preferredAirportIataCodes": null,
  "source": null,
  "status": null,
} satisfies ResolvedOriginReceipt

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ResolvedOriginReceipt
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


