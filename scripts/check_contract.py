"""Verify the frozen public surface and examples, optionally against a fresh export."""

import argparse
import copy
import json
from pathlib import Path
import re
import urllib.request

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.0.0"
BASE = "https://api.myescapeplan.app"
PREFIX = "/api/v1/business/"
EXAMPLES = {
    "anchor": "DiscoveryRequest",
    "structured": "DiscoveryRequest",
    "exact": "DiscoveryRequest",
    "school": "DiscoveryRequest",
    "total-budget": "DiscoveryRequest",
    "discovery-response": "BusinessDiscoveryResponse",
    "handoff": "BusinessSearchCreateRequest",
    "error": "BusinessErrorEnvelope",
}
# Compare exact paths, not just prefixes: console/admin tooling is not a public API.
ROUTES = {
    "POST discovery": "createDiscovery",
    "GET discovery/destinations": "lookupDestinations",
    "POST discovery/{discovery_id}/hotel-choices": "listDiscoveryHotelChoices",
    "POST catalogue/matches": "matchCatalogue",
    "GET usage": "getUsage",
    "POST searches": "createSearch",
    "GET searches": "listSearches",
    "GET searches/{search_id}": "getSearch",
    "DELETE searches/{search_id}": "cancelSearch",
    "GET searches/{search_id}/results": "getSearchResults",
    "GET searches/{search_id}/results/{result_id}": "getSearchResult",
    "GET searches/{search_id}/results/{result_id}/details": "getSearchResultDetails",
    "GET searches/{search_id}/events": "streamSearchEvents",
}


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def verify_contract(contract):
    assert contract["info"]["version"] == VERSION and contract["openapi"].startswith("3.1.")
    assert contract["servers"] == [{"url": BASE}]
    schemes = contract["components"]["securitySchemes"]
    assert set(schemes) == {"BusinessApiKey"}
    assert tuple(schemes["BusinessApiKey"][k] for k in ("type", "in", "name")) == ("apiKey", "header", "X-API-KEY")
    routes = {}
    for path, methods in contract["paths"].items():
        assert path.startswith(PREFIX)
        for method, op in methods.items():
            routes[f"{method.upper()} {path[len(PREFIX):]}"] = name = op["operationId"]
            assert op["security"] == [{"BusinessApiKey": []}], name
            keys = [p for p in op.get("parameters", []) if p["name"] == "Idempotency-Key"]
            if name in {"createDiscovery", "createSearch"}:
                assert len(keys) == 1 and keys[0]["required"], name
            else:
                assert not keys, name
    assert routes == ROUTES, routes
    for name, schema in contract["components"]["schemas"].items():
        private = {"debug_info", "advisor_selections", "spec_hash", "run_id", "use_profile", "candidate_id", "plan_id", "opportunity_set_id"}
        assert not private.intersection(schema.get("properties", {})), name
    expected = copy.deepcopy(contract)
    expected["paths"].pop(PREFIX + "searches/{search_id}/events")
    assert expected == read("openapi/sdk-v1.0.json"), "SDK spec may omit only streaming"


def verify_examples(contract):
    files = sorted((ROOT / "examples/http").glob("*.json"))
    assert {file.stem for file in files} == EXAMPLES.keys()
    for file in files:
        schema = {"components": contract["components"], "$ref": "#/components/schemas/" + EXAMPLES[file.stem]}
        Draft202012Validator(schema, format_checker=FormatChecker()).validate(read(file))
    reply, handoff = read("examples/http/discovery-response.json"), read("examples/http/handoff.json")
    first = reply["opportunities"][0]
    assert handoff == {
        "discovery_id": reply["discovery_id"],
        "opportunity_id": first["opportunity_id"],
        "date_option_id": first["date_options"][0]["date_option_id"],
    }


def verify_clients():
    for lang in ("typescript", "python"):
        manifest = read(lang + "/.mep-generated-files.json")
        assert manifest["canonicalContract"] == "openapi/openapi.json"
        assert manifest["sourceContract"] == "openapi/sdk-v1.0.json"
        assert all((ROOT / lang / p).is_file() for p in manifest["files"])
        assert (ROOT / lang / "LICENSE").read_text(encoding="utf-8").startswith("MIT License")
    assert read("typescript/package.json")["version"] == VERSION
    assert f'version = "{VERSION}"' in (ROOT / "python/pyproject.toml").read_text(encoding="utf-8")
    ts = (ROOT / "typescript/src/apis/BusinessTravelAPIApi.ts").read_text(encoding="utf-8")
    py = (ROOT / "python/myescapeplan/api/business_travel_api_api.py").read_text(encoding="utf-8")
    for name in ROUTES.values():
        snake = re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()
        generated = name != "streamSearchEvents"
        assert (f"async {name}(" in ts) == generated, name
        assert (f"async def {snake}(" in py) == generated, snake


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimisation; contract assertions are required")
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--against", type=Path, help="Local Business v1 JSON from the server exporter")
    source.add_argument("--live", action="store_true", help="Compare the public, unauthenticated production spec")
    args = parser.parse_args()
    canonical = read("openapi/openapi.json")
    verify_contract(canonical)
    verify_examples(canonical)
    verify_clients()
    if args.against:
        assert canonical == read(args.against.resolve()), "Server export differs from SDK snapshot"
    if args.live:
        request = urllib.request.Request(BASE + PREFIX + "openapi.json", headers={
            "User-Agent": f"MyEscapePlan-SDK/{VERSION} (contract check)", "Accept": "application/json",
        })
        with urllib.request.urlopen(request, timeout=15) as result:
            assert json.load(result) == canonical, "Published schema differs; hold release"
    print(f"Checked {len(ROUTES)} routes, {len(EXAMPLES)} examples and both SDKs.")
