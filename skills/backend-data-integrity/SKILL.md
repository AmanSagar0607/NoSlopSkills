---
name: backend-data-integrity
description: Design or modify API contracts, server business rules, relational schemas, migrations, and concurrent writes while preserving data invariants. Use for backend/data changes; exclude UI-only polish and general infrastructure work.
license: MIT
---

# Backend and data integrity

Inspect callers, routes, services, authorization boundaries, schema/ORM/migrations, and existing tests. Establish the invariant and compatibility contract before editing. Use the project's database and framework; this skill does not prescribe PostgreSQL or a new service architecture.

## Contract and write path

- Define accepted input, defaults, null/missing behavior, validation, response shape, errors, and pagination/order where applicable. Trace existing consumers before breaking public behavior.
- Validate and authorize on the server for the authenticated actor, resource, action, and tenant. Client-provided roles, tenant IDs, and hidden controls are not proof of permission. Preserve existing enforcement and coordinate deeper security review when requested.
- Identify the transaction boundary and all competing writers. Make database constraints authoritative for persistent invariants; application pre-checks alone can race.
- For retryable writes, decide whether an idempotency key or natural unique operation key is required. Bind it to the actor/tenant and operation; define duplicate replay, conflicting payload, expiration, and concurrent behavior. Do not confuse disabling a UI button with server idempotency.
- Use parameterized queries and existing data-access conventions. Expose recoverable errors without leaking sensitive details. Avoid queues, caches, and microservices absent a real requirement.

## Schema and migration

Load [schema and migration checks](references/schema-and-migrations.md) only for persistent data changes. For API-only changes, verify consumers and error cases without manufacturing a migration task.

## Verification

Exercise valid, invalid, unauthorized, forbidden, and cross-tenant cases where relevant. For write changes, test rollback and competing/retried requests against a real supported test database when available. Record the engine/version and isolation assumptions; an in-memory mock does not prove database concurrency behavior.

Report the contract/invariant, focused implementation, migration/rollback implications, checks/results, and residual gaps. No deployment or destructive data operation is implied by design approval.

Maintainer examples: [evals/eval.md](evals/eval.md). Official references are in the schema guide; consult current framework/engine documentation for version-specific behavior.
