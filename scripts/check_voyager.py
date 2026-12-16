"""Optional local smoke with a Voyager checkout and its installed dependencies."""
from pathlib import Path
import json
import sys

# Run in a trusted Voyager backend checkout with its Python environment.
sys.path.insert(0, str(Path.cwd()))

from pydantic import ValidationError
from api.schemas.business_api import BusinessErrorEnvelope, BusinessSearchCreateRequest
from api.schemas.business_discovery_public import BusinessDiscoveryResponse
from api.schemas.discovery import DiscoveryRequest


examples = Path(__file__).resolve().parents[1] / "examples/http"
models = {"error": BusinessErrorEnvelope, "handoff": BusinessSearchCreateRequest,
          "discovery-response": BusinessDiscoveryResponse}
for path in sorted(examples.glob("*.json")):
    models.get(path.stem, DiscoveryRequest).model_validate_json(path.read_bytes())

structured = DiscoveryRequest.model_validate_json((examples / "structured.json").read_bytes())
assert structured.query == "anywhere"
assert structured.preferences.interests == ["food", "history"]
assert structured.origin.iata_code == "LGW"
typed = json.loads((examples / "exact.json").read_text(encoding="utf-8"))["party"]
for model, invalid in [
    (DiscoveryRequest, {"party": dict(typed, children=0)}),
    (DiscoveryRequest, {"dates": {"include_nearby_dates": True}}),
    (DiscoveryRequest, {"dates": {"start": {"earliest": "2027-05-02"}, "date_text": "in May"}}),
    (DiscoveryRequest, {"categories": ["events"]}),
    (DiscoveryRequest, {"commercial_priority_enabled": True}),
    (DiscoveryRequest, {"interests": ["food"]}),
    (DiscoveryRequest, {"destination_ids": ["12345678-4321-1234-1234-123456789012"] * 51}),
    (BusinessSearchCreateRequest, {"opportunity_id": "unpaired"}),
    (BusinessSearchCreateRequest, {"discovery_id": "example", "opportunity_id": "a",
                                 "dates": json.loads((examples / "school.json").read_text(encoding="utf-8"))["dates"]}),
]:
    try:
        model.model_validate(invalid)
    except ValidationError:
        continue
    raise AssertionError(f"Unexpectedly accepted {invalid}")
print("Voyager request, response and rejection checks passed.")
