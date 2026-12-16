
# WidgetPublishedChoicesResponse


## Properties

Name | Type
------------ | -------------
`display` | [{ [key: string]: WidgetPublishedHotelDisplay; }](WidgetPublishedHotelDisplay.md)
`indicativeGuidance` | [{ [key: string]: WidgetIndicativeRateGuidance; }](WidgetIndicativeRateGuidance.md)
`liveVerified` | boolean
`products` | [Array&lt;WidgetPublishedProductChoice&gt;](WidgetPublishedProductChoice.md)

## Example

```typescript
import type { WidgetPublishedChoicesResponse } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "display": null,
  "indicativeGuidance": null,
  "liveVerified": null,
  "products": null,
} satisfies WidgetPublishedChoicesResponse

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as WidgetPublishedChoicesResponse
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


