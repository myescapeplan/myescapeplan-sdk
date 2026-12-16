# Contributing

## Generated sources

The API and model files in `typescript/src`, `python/myescapeplan`, and their
generated documentation are produced from the Business OpenAPI contract. Do
not normally edit generated API or model files by hand.

Canonical API changes originate in the Voyager repository and its OpenAPI
generation/post-processing logic. The 1.0-capable generation command synchronises
the checked-in contract snapshots, package metadata, manifests, and generated
clients into this repository:

```bash
cd ../Voyager/backend
uv run python scripts/generate_public_sdks.py --output ../../myescapeplan-sdk
```

This assumes `Voyager` and `myescapeplan-sdk` are sibling directories. Use an
explicit absolute path instead if your checkout layout differs.

The generator needs an existing checkout of this repository. It writes only
the two contracts, the files listed in each `.mep-generated-files.json` and
the package support files. It never creates or overwrites this guide, the
README files, examples, workflows, the changelog or
`docs/BusinessTravelAPIApi.md`. Generate in a clean worktree, inspect the
diff, run the checks below, and do not manually copy models.

SDK v1.0 is generated from `openapi/sdk-v1.0.json`, which intentionally omits
the progressive streaming endpoint present in `openapi/openapi.json`.

Generated files are tracked in `typescript/.mep-generated-files.json` and
`python/.mep-generated-files.json`. A regeneration may overwrite generated
changes, so a pull request changing generated code should include the
corresponding Voyager/OpenAPI or generator change.

## Local validation

TypeScript package:

```bash
cd typescript
npm ci
npm run build
npm pack --dry-run
```

Python package:

```bash
cd python
python -m build
python -m twine check dist/*
```

The CI workflow additionally installs the packed artifacts into clean Node.js
and Python environments and tests the public imports. Do not publish packages
from local development or ordinary CI.

## Python packaging metadata

Modern PEP 517 builds use `pyproject.toml` as the authoritative metadata
source. `setup.py` remains aligned for legacy tooling; removing that deliberate
duplication is deferred until a separate packaging cleanup so this release
does not risk changing installation behavior.

### Contract and wire checks

From the repository root, with the local Python SDK installed and TypeScript
built, run the following. The generated full JSON snapshot is the public
download. The SDK input is a derived artifact, not a second API definition.

```bash
python -m pip install jsonschema openapi-spec-validator
openapi-spec-validator openapi/openapi.json
openapi-spec-validator openapi/sdk-v1.0.json
python scripts/check_contract.py
python scripts/check_python.py
node scripts/check_typescript.cjs
```

For a fresh runtime comparison, run the following with a trusted Voyager
backend environment. It exports the mounted Business routes to a temporary
file and tests examples, the JSON the generated Python client sends for them,
and invalid inputs with Pydantic. No partner keys or
paid searches are required.

```bash
sdk=$PWD
cd ../Voyager/backend
out=$(mktemp)
uv run python scripts/generate_openapi.py --audience business --output "$out"
uv run python "$sdk/scripts/check_voyager.py"
cd "$sdk"
python scripts/check_contract.py --against "$out"
```

Run `python scripts/check_contract.py --live` before releasing. This reads
only the public hosted schema. Any drift or network failure blocks publication;
staging a newer SDK in a feature branch must not weaken this check. Cloud CI
runs offline checks on every change and the hosted comparison at release.
