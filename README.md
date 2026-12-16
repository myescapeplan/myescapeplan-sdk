# MyEscapePlan Business API v1

Start with **Discovery** to rank destinations and dates. It returns suggestions,
not live prices, held inventory or a booking. Only submit a separate **Verified
Search** when you intend to check selected offers and consume that allowance.

[OpenAPI 3.1 download](openapi/openapi.json) · [Hosted API schema](https://api.myescapeplan.app/api/v1/business/openapi.json) · [Developer hub](https://business.myescapeplan.app/developers) · [Examples](examples/) · [v1 migration notes](CHANGELOG.md)

## 1. Check your environment

Use a trusted server. Keep the key out of URLs, logs, browser bundles and mobile
apps. Use the API origin and key supplied for your environment. The example
origin below is production. The generated clients expect an **origin only**,
not the `/api/v1/business` suffix. Override TypeScript `Configuration.basePath`
or Python `Configuration.host` when you have been issued a different origin.

```bash
export MEP_ORIGIN=https://api.myescapeplan.app
curl --fail-with-body "$MEP_ORIGIN/api/v1/business/usage" \
  -H "X-API-KEY: $MYESCAPEPLAN_API_KEY"
```

Confirm `environment` (`test` or `live`), `scopes`, `allowance_scope` and
remaining usage before submitting work. The server provisions the environment
on the credential; it is not a request option. Use a test key for integration
and a separately issued live key for production. Do not mix identifiers, keys
or stored results between environments or clients. Test access is not a promise
of unlimited requests, synthetic inventory or lack of metering.

| Scope | Operations under `/api/v1/business` |
| --- | --- |
| Valid Business key and active account | `GET /usage` |
| `travel.discovery` | `POST /discovery`, `GET /discovery/destinations`, `POST /catalogue/matches`, `POST /discovery/{discovery_id}/hotel-choices` |
| `travel.search` | `POST /searches`, list, status, cancellation, results, details and events |

The schema itself is public without a key. The scopes above are server checks,
not OAuth scopes to add to the header. Some features also require specific
catalogue and commercial configuration.

## 2. Request a shortlist without a prompt

[This complete JSON request](examples/http/structured.json) asks for four nights
from Gatwick, departing 1–20 May and returning by 24 May, two adults, a GBP 450
per-person ceiling and an interest in food and history. Change the sample
dates to future dates before use. From this checkout:

```bash
# Create and persist a new key once per logical request.
key=$(python -c 'import uuid; print(uuid.uuid4())')
curl --fail-with-body "$MEP_ORIGIN/api/v1/business/discovery" \
  -H "X-API-KEY: $MYESCAPEPLAN_API_KEY" \
  -H "Idempotency-Key: $key" -H 'Content-Type: application/json' \
  --data-binary @examples/http/structured.json
```

Omit `query` for structured input. With no destination IDs the planner can
consider an open destination set. No-prompt does not guarantee no language
model processing. For a known set, look up canonical IDs with
`GET /discovery/destinations?q=Lisbon&limit=5` and pass up to **50** UUIDs in
`destination_ids`. These IDs constrain eligibility; they are not a way to
upload a whole catalogue. The `limit` field accepts 1–50. The service can
return fewer (including none); its default configured candidate ceiling is 20.

### Make intent unambiguous

- **When:** Use [exact dates](examples/http/exact.json) for specific local
  departure and checkout dates. `include_nearby_dates: true` requires both;
  alternatives are not a silent change to the original pair. For flexible
  dates use `start.earliest/latest` for departure, `end.earliest/latest`
  for return, and optionally `outer_window` to contain the trip. The outer
  window needs at least one endpoint bound. Do not combine endpoint bounds
  with scalar dates or `date_text`. `calendar_control` is an alternative
  structured calendar selection, not another layer on those fields.
- **School holidays:** Use [a published school break](examples/http/school.json)
  only after confirming the school follows that calendar. The current reviewed
  calendar is GB-NIR, revision `ni-de-2026-27-v1`. Supply `duration_nights`
  and no other date selection. Departure and checkout must fit within the
  chosen break. Do not infer jurisdiction from an airport or destination.
  The example is date-sensitive. Never refresh an expired choice silently.
- **Known commitments:** [An anchor](examples/http/anchor.json) supplies the
  place and local dates of an event already known to you. Default `cover`
  includes the full interval; `overlap` needs a shared date. Neither verifies
  the event or guarantees an arrival time.
- **Who:** Supply scalar `party.adults` and `party.children` when known.
  For richer evidence use `party.authority` **instead**, including its own
  typed counts and ages, as in the exact example. Do not also send the two
  scalar counts, even zero. An unclassified total is not an adult count.
  Read `interpreted_request.traveller_authority` rather than treating legacy
  display defaults as confirmed composition.
- **What:** Put interests in `preferences.interests` (up to 20 strings), not
  at the top level. These are preferences, not guaranteed availability.
  Request eligible products such as `flights`, `hotels` or `vacation_rentals`;
  `events` is not a supported request category. Use an array for
  `flight.cabin_class`. For destination airport filters, omission or null
  means unrestricted; an empty list permits **no** airport. Supply an origin
  when you need flight options.
- **Budget:** `amount` is a ceiling; `min_amount` is a floor. Supply at least
  one bound, an ISO currency and either `scope` or a more specific `basis`.
  With `basis`, omit `scope` ([a GBP 900 total](examples/http/total-budget.json));
  never contradict it. Without either, the scope is `per_person`.
- **Language:** Set `locale` for presentation. `language` is the compatibility
  alias. Do not depend on every destination label, reason or provider string
  being translated.
- **Commercial policy:** Eligibility, supplier policy and priority are
  provisioned for the client. A request cannot turn them on or override
  them. A required policy that is unavailable can stop the request. Do not
  retry with a broader destination set to bypass it.

### Read the response

[Illustrative response](examples/http/discovery-response.json). HTTP 200 with
`status: no_results` is a valid outcome. Otherwise show opportunities by
`rank`, using each destination's `display_name`, date options, reasons, fit
and evidence where supplied. Check warnings and authority before assuming all
preferences were satisfied. `search_inputs_available` is input readiness, not
availability. Discovery reports `verification_status: not_verified`.

The returned `expires_at` is authoritative. The continuation lifetime defaults
to four hours, not an offer guarantee. Do not construct IDs from a destination
name or date; the sample IDs illustrate relationships and cannot be replayed.

### Catalogue and published choices

`POST /catalogue/matches` matches your supplied products to **either** an owned
Discovery **or** known destinations. It requires enabled, bound catalogue
access. Matching is request-scoped; it neither persists a catalogue nor verifies
availability. Preserve the returned policy evidence and match reasons.
`POST /discovery/{discovery_id}/hotel-choices` takes the returned
`opportunity_id` and `date_option_id` for eligible published hotel choices.
Indicative guidance is not a live quote. Neither operation creates a search job.

## 3. Verify only after choosing

Submit [the handoff shape](examples/http/handoff.json) to `POST /searches`
using a **new** idempotency key and the actual IDs from one unexpired response.
`discovery_id` and `opportunity_id` go together; supply the matching optional
`date_option_id` to select one date. Do not resend a school calendar or
`trip_anchor`: verification reuses the saved selection. Standalone searches
can also take structured intent. `max_results` is 1–10. An optional
`X-Client-Reference` (up to 128 characters) is not an idempotency key.

- HTTP **202** means accepted, not priced. Follow `links` or poll
  `GET /searches/{search_id}` with backoff and a deadline. `queued`, `planning`
  and `running` are not terminal. Stop on `completed`, `partial`, `failed`
  or `cancelled`. Do not automatically create a second job on a timeout.
- On completion or partial success inspect `/results`, then
  `/results/{result_id}` or `/results/{result_id}/details` under that job.
  Pass a returned `date_option_id` to details where appropriate. Show only
  priced components; missing price is not zero. Do not sum unrelated offers
  to invent a package total. Check freshness before booking elsewhere.
- `GET /searches` lists owned jobs with cursor pagination. `DELETE
  /searches/{search_id}` requests cancellation. `GET /searches/{search_id}/events`
  is progressive NDJSON, not a JSON list. Use raw HTTP and the `after`
  cursor for replay. If replay has expired, read job status and results.

## 4. Control spend and retries

`GET /usage` reports the current period and effective limits, not a reservation
or throughput guarantee. Monthly allowances can be client-specific or pooled
at account level. A plan or key can have overrides. Reference defaults:

| Plan | Discovery/month | Discovery/min | Verified Searches/month | Active Verified Search jobs |
| --- | ---: | ---: | ---: | ---: |
| Trial | 2,500 | 10 | 100 | 1 |
| Starter | 50,000 | 30 | 500 | 3 |
| Growth | 250,000 | 60 | 2,500 | 10 |
| Scale | 1,000,000 | 150 | 10,000 | 25 |

- **Discovery:** `rate_limits.discovery_per_minute` is not an in-flight
  allowance. A separate shared capacity guard can reject simultaneous calls;
  no per-client Discovery concurrency is promised by `usage.concurrency`.
  Bound parallelism and respect backpressure. Rate limits also apply to
  retries. One admitted execution counts even with no results or a later
  execution error. Admission-capacity rejection does not count. Lookup,
  catalogue matching and published choices have independent rate guards.
- **Verified Search:** `concurrency` covers active jobs. Reservations count
  towards `verified_searches.allowance_used`. Completed or partial jobs with
  usable results normally consume allowance. Confirmed cache-only replays,
  failures, cancellations and zero-result jobs do not permanently consume it.
- **Idempotency:** For Discovery and search creation use 1–128 characters
  from `A–Z a–z 0–9 . _ : -`. Preserve the same key, environment, client and
  unchanged body for a retry of the same logical operation. Use a fresh key
  when changing the body. Idempotency is not indefinite storage. Never use
  a fresh key just to retry an ambiguous response.
- **Errors:** Parse [the Business error envelope](examples/http/error.json).
  Use `error.code` and `error.retryable`, not text or HTTP status alone.
  Only retry a retryable failure within a bounded deadline. Honour
  `Retry-After` when present; otherwise back off with jitter. A network or edge
  failure may not contain JSON. Preserve the original idempotency key.

| Status | Action |
| --- | --- |
| 400 / 422 | Correct invalid syntax, inputs or incompatible constraints. |
| 401 / 403 | Check the key, environment, active account, scopes and entitlements. |
| 404 | Check feature access, ownership and IDs. Do not infer inventory availability. |
| 409 | Check for a reused key with changed input, policy conflict, Discovery snapshot mismatch or unavailable result state. Never bypass policy. |
| 410 | Expired or missing handoff, incompatible snapshot or expired event replay. Recover at the appropriate step. A new Discovery may consume allowance. |
| 425 | Not ready. Wait if retryable; poll the existing job rather than resubmitting it. |
| 429 | Rate or job concurrency may be temporary. An exhausted monthly allowance is not a short retry. Inspect usage and the error code. |
| 500 / 503 / 504 | Handle unavailable or timed-out processing according to retryability. Stop at the deadline. |

## SDKs and versioning

[TypeScript](typescript/) and [Python](python/) are server-side clients built
from [the SDK input](openapi/sdk-v1.0.json). Use the checkout instructions,
not registry installs. They omit only the streaming operation. Full HTTP API
details remain in [the canonical public snapshot](openapi/openapi.json).

The API namespace is `/api/v1/business`. Contract and package versions start
at **1.0.0**; OpenAPI **3.1** describes the schema language, not an API version.
This unreleased baseline reconciles older previews, including breaking
differences described in the [changelog](CHANGELOG.md). After release,
preserve supported v1 requests and responses. Fix documentation with a patch,
introduce compatible opt-in capabilities in a minor revision and reserve
incompatible wire changes for a new major or explicitly negotiated contract.
Adding fields to a closed response is not automatically compatible. There is
no partner-specific API fork.

[Contribution and release checks](CONTRIBUTING.md) · [Security](SECURITY.md) · [API terms](https://business.myescapeplan.app/api-terms)
