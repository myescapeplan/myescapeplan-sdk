// Check JSON actually written by the generated client. Never submit to a remote API.
const assert = require("node:assert/strict");
const sdk = require("../typescript/dist");
const fixture = name => require("../examples/http/" + name + ".json");

for (const name of ["structured", "school", "anchor", "exact"]) {
  const request = sdk.DiscoveryRequestFromJSON(fixture(name));
  const wire = JSON.parse(JSON.stringify(sdk.DiscoveryRequestToJSON(request)));
  assert.deepEqual(wire, fixture(name));
}
assert.deepEqual(sdk.DiscoveryRequestToJSON({ destinationAirportIataCodes: [] }).destination_airport_iata_codes, []);
const reply = sdk.BusinessDiscoveryResponseFromJSON(fixture("discovery-response"));
assert.equal(reply.opportunities[0].dateOptions[0].startDate.toISOString().slice(0, 10), "2027-05-05");
assert.equal(reply.opportunities[0].opportunityId, sdk.BusinessSearchCreateRequestFromJSON(fixture("handoff")).opportunityId);
console.log("TypeScript SDK request and response checks passed.");
