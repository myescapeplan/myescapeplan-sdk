# SDK examples

These examples call the production Business API from a trusted server-side
environment. Set `MYESCAPEPLAN_API_KEY` before running them, and do not expose
the key in browser bundles, mobile apps or public source code.

The SDK packages are currently distributed from this repository rather than
from npm or PyPI.

## HTTP examples

Start with the [request guide](../README.md). Files under [http/](http/)
are illustrative JSON, not credentials or live receipts. Refresh future dates,
choose a supported school calendar if applicable, and use only IDs returned to
your client. The response and error files are output examples, not request bodies.
To run the catalogue examples also supply a canonical destination UUID in
`MYESCAPEPLAN_DESTINATION_ID` with catalogue access enabled. Both runnable Discovery
examples make a new metered request on each invocation.

## TypeScript

Build the local TypeScript package, make it available to the example's Node
environment, then run:

```bash
npm ci --prefix typescript
npm run build --prefix typescript
cd examples/typescript
npm install
npm run example
```

## Python

Install the local Python package in the active environment, then run:

```bash
python -m pip install -e python
python examples/python/discovery.py
```
