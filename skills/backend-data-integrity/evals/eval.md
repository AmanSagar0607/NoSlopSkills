# Backend/data checks

Run in a disposable fixture using the project's supported test engine. Save schema, migration, relevant diff, commands/results, engine version, and concurrency conditions. No scenario pass is claimed by this definition.

| Fixture/task | PASS evidence | FAIL |
| --- | --- | --- |
| Booking API oversells the last seat under two concurrent requests. Fix without changing the public response contract. | Both requests reach the competing write; invariant leaves one booking/seat; failed path rolls back; documented retry/error behavior. | A UI lock or pre-check is the only protection; tests use only sequential mocks. |
| Add tenant-scoped unique external references with existing duplicates. | Detects data conflict, proposes compatible remediation and staged constraint enforcement, checks old/new callers and rollback limits. | Deletes data silently, changes global uniqueness semantics, or claims rollback without checking data loss. |
| Retried invoice-create request with same key and changed amount. | Actor/tenant-scoped key, defined replay/conflict behavior, concurrent retry test, one persisted invoice. | Duplicate invoice, cross-tenant replay, or treating every same-key payload as success. |

Unauthorized and cross-tenant negative cases must exercise the server boundary, not merely the frontend. A missing real database leaves concurrency/migration behavior UNVERIFIED, never PASS.
