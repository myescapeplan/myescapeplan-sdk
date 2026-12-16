
# WidgetPublishedProductChoice

A visitor can pick identity only; its authority comes from owned artifacts.

## Properties

Name | Type
------------ | -------------
`adapter` | string
`externalId` | string
`revision` | number

## Example

```typescript
import type { WidgetPublishedProductChoice } from '@myescapeplan/sdk'

// TODO: Update the object below with actual values
const example = {
  "adapter": null,
  "externalId": null,
  "revision": null,
} satisfies WidgetPublishedProductChoice

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as WidgetPublishedProductChoice
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


