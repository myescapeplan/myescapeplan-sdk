"""Exercise generated models without calling remote services."""
import json
from pathlib import Path

from myescapeplan import Configuration
from myescapeplan.models.business_discovery_response import BusinessDiscoveryResponse
from myescapeplan.models.business_search_create_request import BusinessSearchCreateRequest
from myescapeplan.models.discovery_request import DiscoveryRequest


ROOT = Path(__file__).resolve().parents[1] / "examples" / "http"


def fixture(name):
    return json.loads((ROOT / f"{name}.json").read_text(encoding="utf-8"))


for name in ("structured", "school", "anchor", "exact", "total-budget"):
    original = fixture(name)
    request = DiscoveryRequest.from_dict(original)
    wire = json.loads(request.to_json())
    # Omitted presence-sensitive fields must stay omitted on the wire: a
    # filled-in scope conflicts with the total basis and Voyager rejects it.
    if name == "total-budget":
        assert "scope" not in wire["budget"], wire["budget"]
        assert set(wire["party"]) - {"authority"} == {"adults"}, wire["party"]
    # No unsolicited traveller counts or airport restrictions.
    if name == "exact":
        assert set(wire["party"]) == {"authority"}, wire["party"]
        assert wire["flight"]["cabin_class"] == ["economy"]
        assert wire["party"]["authority"]["child_ages"] == [7]
    if name == "anchor":
        assert wire["trip_anchor"]["required_presence"] == original["trip_anchor"]["required_presence"]
    assert wire.get("destination_airport_iata_codes") is None
    assert "query" not in wire or not wire["query"]
    for key, value in original["dates"].items():
        assert wire["dates"][key] == value, key
assert DiscoveryRequest(destination_airport_iata_codes=[]).to_dict()["destination_airport_iata_codes"] == []
response = BusinessDiscoveryResponse.from_dict(fixture("discovery-response"))
assert response.opportunities[0].date_options[0].start_date.isoformat() == "2027-05-05"
assert BusinessSearchCreateRequest.from_dict(fixture("handoff")).opportunity_id == response.opportunities[0].opportunity_id
assert Configuration().host == "https://api.myescapeplan.app"
print("Python SDK request and response checks passed.")
