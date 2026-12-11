---
name: aman-sagar-product-engineer
description: Deliver a product or feature through requirements, UI design, implementation, debugging, API/data integrity, security review, and release verification. Use when a single self-contained product-engineering skill is requested; apply only the disciplines relevant to the task.
license: MIT
---

# Aman Sagar Product Engineer

One invocation covers the seven NoSlopSkills disciplines. All required guides are bundled here; no companion skill, framework, executable, or paid service is required. Use the project's existing tools and conventions.

## Select the work

Inspect the user's request, repository instructions, current working changes, existing implementation, and available evidence. Preserve unrelated work. Load only the relevant guides below; do not load every guide or run every lifecycle stage for a small change.

| Task or uncertainty | Bundled guide |
| --- | --- |
| Multi-stage feature, routing, handoff, context continuity | [Engineering orchestration](references/modules/product-engineering-orchestrator/guide.md) |
| Rough idea, user need, scope, requirements, acceptance criteria | [Product requirements](references/modules/product-requirements/guide.md) |
| New UI, visual improvement, responsive/accessibility audit | [Aman Sagar design rules](references/modules/aman-sagar-design-rules/guide.md) |
| Incorrect behavior, duplicate saves, failing tests | [Evidence-first debugging](references/modules/evidence-first-debugging/guide.md) |
| API, server business rules, schema, migration, retry/concurrency | [Backend and data integrity](references/modules/backend-data-integrity/guide.md) |
| Requested threat model, secure implementation, security review | [Application security](references/modules/application-security-review/guide.md) |
| Quality gates, test evidence, recovery and operational readiness | [Release readiness](references/modules/release-readiness/guide.md) |

Supporting examples, design profiles, operating modes, and evaluation documents are beside each guide. Follow their relative links only when relevant. Use bundled guidance rather than activating separately installed copies of the same skills for the same work.

## Carry the task through

1. Establish the intended behavior, constraints, and observable acceptance criteria. For a narrow known task, a short statement is enough; material uncertainty may need requirements research.
2. Inspect affected callers, components, tokens, data contracts, and permission boundaries. Choose the smallest implementation consistent with the existing identity and architecture.
3. Implement authorized changes and verify the affected flow. Connect requirements to actual checks; include applicable failure, retry, permission, keyboard, responsive, and data-integrity cases. Read additional bundled guides when the change crosses their boundaries.
4. Fix failures within scope and recheck. Report blocked or unavailable checks explicitly. A successful build, screenshot, or scan does not prove complete functionality, accessibility, security, or production readiness.

Audit-only requests remain read-only. A UI polish request does not authorize a redesign; a readiness review does not authorize deployment. Use existing authorization for external actions and do not infer permission from this skill. Never invent data, research, tests, or quality scores.

## Completion and reporting

Report the delivered behavior, relevant disciplines applied, exact checks/results, and remaining material gaps. Preserve a short source-linked handoff for unfinished multi-session work. Declare completion only for the requested scope; never promise zero bugs or comprehensive security.

Examples: “Polish this toolbar” loads design guidance and checks existing actions; “Fix duplicate saves” starts with debugging and examines server idempotency if the evidence warrants it; “Build tenant-scoped exports” combines requirements, API/data, relevant security, and release checks.

Original NoSlopSkills content by Aman Sagar, under [MIT](LICENSE.md). The [bundle manifest](bundle-manifest.json) records source provenance. Maintainer acceptance criteria are in [evals/eval.md](evals/eval.md); do not run the whole evaluation suite during ordinary product work.
