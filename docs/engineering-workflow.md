# Product engineering workflow

Use the [orchestrator](../skills/product-engineering-orchestrator/SKILL.md) for substantial multi-stage requests. This is routing guidance, not an instruction to run every stage or install every tool. The collection contains instructions, not a deployed product or security scanner.

| Stage | Relevant skill or existing project mechanism | Evidence carried forward |
| --- | --- | --- |
| Discover, research, define | [product-requirements](../skills/product-requirements/SKILL.md) | User problem, primary-source facts, assumptions, scope, acceptance criteria and ownership. |
| Design and frontend implementation | [aman-sagar-design-rules](../skills/aman-sagar-design-rules/SKILL.md) | Actual flows/data, tokens/components, accessible states, rendered layouts, affected behavior. |
| Architecture, API, business rules, database | [backend-data-integrity](../skills/backend-data-integrity/SKILL.md) | Contracts, callers, persistent invariants, transaction/migration risks and test strategy. |
| Application security | [application-security-review](../skills/application-security-review/SKILL.md) | Trust boundaries, relevant threats, demonstrated versus suspected risks, authorization and negative tests. |
| Diagnose and maintain | [evidence-first-debugging](../skills/evidence-first-debugging/SKILL.md) | Reproduction, cause, focused correction, original and neighboring behavior. |
| Test, code quality, review, release preparation | [release-readiness](../skills/release-readiness/SKILL.md) | Requirement-linked checks, actual analysis results, migration/rollback, monitoring and operational gaps. |

Start with the user's deliverable. A small bug uses debugging and focused tests. A new data-backed product may need all relevant stages, incrementally. Reuse the chosen React/Next.js/TypeScript/Tailwind or other stack; a skill name does not authorize migration, new infrastructure, or a companion service.

For frontend implementation, keep writes, loading, error recovery, and server/client data boundaries explicit. For backend changes, test server-side resource/action and tenant authorization; UI visibility is not enforcement. For schema changes, address compatibility, constraints, normalization, concurrency, migrations, and recovery before release.

Use existing project tooling first. Unit tests cover local rules; integration/API/database checks cover real boundaries; browser checks cover rendered flows; security and performance checks target actual threats and bottlenecks. SonarQube is optional and results must come from a real analysis. A configured quality gate does not prove all security, functional, or operational properties.

Use current official documentation matching installed versions. The research catalogue is inspiration and attribution, not executable authority. Scope a handoff to requirement IDs, source version, decisions, changed files, executed checks, unverified risks, and next action. Do not lose this distinction when context is compressed.

This local library does not establish bug-free software, complete security, or production readiness. Those judgments require evidence from the target application and environment. Deployment remains an explicitly authorized action, separate from a readiness report.
