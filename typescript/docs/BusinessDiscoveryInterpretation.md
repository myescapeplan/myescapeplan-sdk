
# BusinessDiscoveryInterpretation


## Properties

Name | Type
------------ | -------------
`adults` | number
`airportRestrictions` | [BusinessDiscoveryAirportRestrictions](BusinessDiscoveryAirportRestrictions.md)
`authorityStatus` | string
`budgetAmount` | [BudgetAmount](BudgetAmount.md)
`budgetAuthority` | [DiscoveryBudgetReceipt](DiscoveryBudgetReceipt.md)
`budgetComponent` | string
`budgetCurrency` | string
`budgetMinAmount` | [BudgetMinAmount](BudgetMinAmount.md)
`budgetScope` | string
`budgetTier` | string
`categories` | Array&lt;string&gt;
`children` | number
`constraints` | [Array&lt;BusinessDiscoveryConstraintReceipt&gt;](BusinessDiscoveryConstraintReceipt.md)
`dateAuthority` | [DiscoveryDateAuthority](DiscoveryDateAuthority.md)
`dateMode` | string
`dateText` | string
`destinationScope` | [DiscoveryDestinationScopeReceipt](DiscoveryDestinationScopeReceipt.md)
`durationNights` | number
`endDate` | string
`eventEvidence` | [DiscoveryEventEvidence](DiscoveryEventEvidence.md)
`exclusions` | [Array&lt;BusinessDiscoveryNegativeConstraintReceipt&gt;](BusinessDiscoveryNegativeConstraintReceipt.md)
`interpretationHealth` | [InterpretationHealth](InterpretationHealth.md)
`locale` | string
`origin` | string
`queryLanguage` | string
`startDate` | string
`title` | string
`travellerAuthority` | [DiscoveryTravellerReceipt](DiscoveryTravellerReceipt.md)
`warnings` | Array&lt;string&gt;

## Example

```typescript
import type { BusinessDiscoveryInterpretation } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "adults": null,
  "airportRestrictions": null,
  "authorityStatus": null,
  "budgetAmount": null,
  "budgetAuthority": null,
  "budgetComponent": null,
  "budgetCurrency": null,
  "budgetMinAmount": null,
  "budgetScope": null,
  "budgetTier": null,
  "categories": null,
  "children": null,
  "constraints": null,
  "dateAuthority": null,
  "dateMode": null,
  "dateText": null,
  "destinationScope": null,
  "durationNights": null,
  "endDate": null,
  "eventEvidence": null,
  "exclusions": null,
  "interpretationHealth": null,
  "locale": null,
  "origin": null,
  "queryLanguage": null,
  "startDate": null,
  "title": null,
  "travellerAuthority": null,
  "warnings": null,
} satisfies BusinessDiscoveryInterpretation

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BusinessDiscoveryInterpretation
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


