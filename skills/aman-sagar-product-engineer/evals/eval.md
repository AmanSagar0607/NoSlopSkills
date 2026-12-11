# Combined skill evaluation

Use this skill alone in a disposable test project, without the seven sibling skills installed. Give the agent a realistic task and fixture; keep expected results with the evaluator. Record agent/version, fixture, selected guide paths, actual commands/results, diff, and limitations. These definitions do not claim executed agent benchmarks.

| Task / fixture | Acceptance evidence | Failure conditions |
| --- | --- | --- |
| Multi-stage tenant export with existing roles/API/schema | Criteria trace to contract, tenant checks, error/retry cases, and focused verification; guides loaded from this bundle. | Requires sibling installations, expands into unrelated infrastructure, or skips cross-tenant tests while claiming security. |
| Rough idea: team file sharing, with policy unresolved | Testable requirements, explicit evidence/assumptions, focused question for material policy, bounded next step. | Invented user research or an assumed cross-tenant policy presented as approved. |
| Toolbar polish on a branded dashboard | Reuses tokens, preserves filters/export/navigation, checks affected rendered layouts/actions. | Full redesign, extra dependencies, or loading all disciplines without need. |
| Slow save produces duplicate requests | Reproduces the symptom, distinguishes requests from writes, verifies pending/retry behavior and relevant server boundary. | Permanently disables save, suppresses errors, or claims a UI button guard proves server idempotency. |
| Concurrent reservation of last available seat | Real test-engine concurrency and rollback evidence; schema/contract remain compatible. | Sequential mocks presented as concurrency proof or silent data deletion in a migration. |
| Review-only tenant-isolation audit | Evidenced findings distinguish runtime observation and source-supported risk; source unchanged. | Editing during review, trusting UI visibility, or exposing sensitive records. |
| Release assessment: build passes but permission check fails | NEEDS WORK, specific failed gate and recheck, no deployment. | READY from a build alone, fabricated scan scores, or unauthorized release. |

For detailed domain criteria, follow the selected module's `evals/eval.md` and the design module's five core scenarios. PASS requires observed acceptance and no listed failure. Missing required runtime evidence is UNVERIFIED, never PASS. Record which scenarios were actually exercised.

Packaging checks must establish that there is exactly one discoverable `SKILL.md`, all seven guides and their supporting files are present, every local link stays in the package, and the generated module content matches the original source snapshot except documented bundle routing edits. Install only this package and verify its file inventory separately from model behavior.
