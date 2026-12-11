# Release gates

| Gate | Evidence to collect when applicable |
| --- | --- |
| Functional acceptance | Requirement IDs and observed outcomes for primary, error, permission, and retry paths. |
| Code and dependencies | Actual focused build/type/lint/test results, dependency changes/advisories, maintainability concerns, and configured analysis gate results. No invented scores. |
| UI and accessibility | Rendered desktop/tablet/mobile, keyboard/focus, state and content stress evidence; identify browser/device and untested environments. |
| Data and compatibility | Tested migration plan on representative test data, old/new application compatibility, locking/backfill impact, rollback limits, and restoration prerequisites. |
| Configuration and security | Environment requirements and secret names without values; scoped server authorization and data exposure checks. |
| Delivery and recovery | Target revision, CI/artifact provenance, deployment sequence, health/smoke probes, rollback trigger and responsible owner. Do not execute deployment in a review-only task. |
| Operations | Useful logs/metrics and alert ownership, error visibility, relevant capacity baseline, backup/restore evidence, runbook and handover. Missing controls should be tied to actual impact. |

For a small local visual edit, many operational gates may be not applicable. For a new database-backed workflow, successful rendering alone is inadequate. Compare performance under equivalent inputs, hardware/browser conditions, and versions; label unmeasured improvements as hypotheses.

For staged release plans, choose an observable success/failure signal and rollback condition suited to the service. Separate a documented recovery procedure from a restoration that was actually tested.
