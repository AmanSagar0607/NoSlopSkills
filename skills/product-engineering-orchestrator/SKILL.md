---
name: product-engineering-orchestrator
description: Coordinate a multi-stage product or feature across requirements, UI, API/data, security, verification, and release preparation. Use for end-to-end engineering requests; do not activate the entire lifecycle for a narrow bug fix or visual edit.
license: MIT
---

# Product engineering orchestrator

Select the smallest workflow that completes the user's outcome. Inspect the repository, working diff, existing product decisions, and available tooling before routing work. Preserve current changes and the chosen stack.

## Route by the actual deliverable

| Need | Skill to load when available |
| --- | --- |
| Rough idea, uncertain scope, acceptance criteria | `product-requirements` |
| New screen, UI implementation, visual audit | `aman-sagar-design-rules` |
| Incorrect behavior or failing test | `evidence-first-debugging` |
| API contract, business invariant, schema or concurrency | `backend-data-integrity` |
| Threat model or application-security review | `application-security-review` |
| Quality gates, test evidence, migration/operations readiness | `release-readiness` |

Load one relevant entrypoint at a time from the installed collection or project skill directory. Missing companions do not authorize installation: state the missing capability and use available project instructions and official documentation. This orchestrator does not itself spawn agents, open new chats, publish, or deploy.

## Keep the work connected

For a substantial feature, trace user need → acceptance criterion → design/contract → implementation → verification evidence. Investigate high-impact uncertainty before committing to architecture. Choose direct modules and existing tools; add queues, caches, services, or abstractions only for demonstrated requirements.

Maintain a short working record of scope, accepted decisions, affected surfaces, and unresolved assumptions. At a context handoff preserve source locations, completed versus proposed work, commands/results, remaining blockers, and the next action. Reinspect current files on resume.

Only apply stages the change needs. A toolbar alignment fix needs UI review, not a PRD, database design, and security ceremony. A new multi-tenant export needs requirements, server/data boundaries, authorization, failure-path tests, and operational evidence.

Report the delivered behavior, selected skills, checks actually run, and material gaps. Never promise zero bugs or complete security from instructions, static scans, or a successful build.

For maintainer examples and pass/fail checks, use [evals/eval.md](evals/eval.md).

Packaging reference: [Agent Skills specification](https://agentskills.io/specification). Client support and installation do not establish successful execution of a product workflow.
