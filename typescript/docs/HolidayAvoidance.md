
# HolidayAvoidance

Backend-owned public-holiday preference; country-level only.

## Properties

Name | Type
------------ | -------------
`countries` | Array&lt;string&gt;
`destination` | boolean
`origin` | boolean
`unresolvedCountries` | Array&lt;string&gt;

## Example

```typescript
import type { HolidayAvoidance } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "countries": null,
  "destination": null,
  "origin": null,
  "unresolvedCountries": null,
} satisfies HolidayAvoidance

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as HolidayAvoidance
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


