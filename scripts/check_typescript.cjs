// Check JSON actually written by the generated client. Never submit to a remote API.
const assert = require("node:assert/strict");
const sdk = require("../typescript/dist");
const fixture = name => require("../examples/http/" + name + ".json");

for (const name of ["structured", "school", "anchor", "exact", "total-budget"]) {
  const request = sdk.DiscoveryRequestFromJSON(fixture(name));
  const wire = JSON.parse(JSON.stringify(sdk.DiscoveryRequestToJSON(request)));
  assert.deepEqual(wire, fixture(name));
}
// The README shows ISO date construction. Local midnight can mean a different
// UTC date, so verify the generated client sends the intended calendar day.
const anchor = fixture("anchor");
const requiredPresence = anchor.trip_anchor.required_presence;
const anchorRequest = sdk.DiscoveryRequestFromJSON(anchor);
anchorRequest.tripAnchor.requiredPresence.startDate = new Date(requiredPresence.start_date);
anchorRequest.tripAnchor.requiredPresence.endDate = new Date(requiredPresence.end_date);
assert.deepEqual(sdk.DiscoveryRequestToJSON(anchorRequest).trip_anchor.required_presence, requiredPresence);

assert.deepEqual(sdk.DiscoveryRequestToJSON({ destinationAirportIataCodes: [] }).destination_airport_iata_codes, []);
const reply = sdk.BusinessDiscoveryResponseFromJSON(fixture("discovery-response"));
assert.equal(reply.opportunities[0].dateOptions[0].startDate.toISOString().slice(0, 10), "2027-05-05");
assert.equal(reply.opportunities[0].opportunityId, sdk.BusinessSearchCreateRequestFromJSON(fixture("handoff")).opportunityId);
console.log("TypeScript SDK request and response checks passed.");
