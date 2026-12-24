# Changelog

## 1.0.0 · Unreleased

This is the initial v1 baseline, not a second API. The previous preview
snapshot did not describe the current service. Rebuild both clients and check
these differences before adopting the baseline.

| Previous preview | 1.0.0 | Migration |
| --- | --- | --- |
| A scalar cabin class | Array of up to four cabin classes | Send `["economy"]`, not `"economy"`. |
| Empty destination airport list sometimes used as a default | Empty means **no** permitted airport | Omit the field or send null when unrestricted. |
| Scalar party defaults looked like authored facts | Scalar counts or structured authority | Do not mix the two. Regenerate clients to avoid unintended 1/0 counts. |
| Budget `scope` published a `per_person` default, which the Python client sent beside a total `basis` | No request default; `basis` sets the scope, otherwise an omitted scope means `per_person` | Regenerate clients. Omit `scope` when sending `basis`. |
| Generic Discovery response, interpretation, opportunity and date-option model names | Business-prefixed models | Update generated imports; operation names and JSON response nesting remain stable. |
| Catalogue responses without policy evidence | Required `studio_policy` on response, `priority_tier` and `reason_codes` on matches | Refresh strict decoders and mock data. Old fixtures may fail. |
| Restricted stay types, flight and date fields | Hotel property type, minimum hotel class, leg-duration bound, date controls, richer evidence and origin/party/budget constraints | Handle additional enum values, optional data and nulls. Closed response clients must be regenerated. |
| Twelve documented operations | Thirteen including published hotel choices | Twelve generated methods per client; streaming remains raw HTTP only. |
| Supplier-search fields on Discovery opportunities and date options (`search_inputs_available`, `effective_categories`, `provider_effective_destination_airport_iata_codes`, `provider_restriction_consistency_status`) | Removed, along with the `DiscoverySearchInputsAvailable` model | Stop reading them. Use Verified Search for flight and stay availability. |
| Internal event, run and candidate metadata in detail models | Omitted from the public projection | Use public destination, opportunity, search, result and date-option IDs only. |

Use the [integration guide](README.md) for environments, metering and retries.
The 1.0.0 packages are not an announcement of publication. Release is conditional
on a match with the public service. The old pre-release SDK input is superseded
by `openapi/sdk-v1.0.json`; the public download stays at `openapi/openapi.json`.
