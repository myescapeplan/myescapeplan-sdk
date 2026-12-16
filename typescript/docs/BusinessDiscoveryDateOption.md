
# BusinessDiscoveryDateOption


## Properties

Name | Type
------------ | -------------
`dateOptionId` | string
`dateType` | string
`decisionEvidence` | [BusinessTravellerDecisionEvidence](BusinessTravellerDecisionEvidence.md)
`effectiveCategories` | Array&lt;string&gt;
`endDate` | Date
`nights` | number
`startDate` | Date

## Example

```typescript
import type { BusinessDiscoveryDateOption } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "dateOptionId": null,
  "dateType": null,
  "decisionEvidence": null,
  "effectiveCategories": null,
  "endDate": null,
  "nights": null,
  "startDate": null,
} satisfies BusinessDiscoveryDateOption

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BusinessDiscoveryDateOption
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


