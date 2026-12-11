# Phase 8 research and engineering audit

Date: 2026-12-11. Work is local only; no commit, push, publication, deployment, or change to another project. The earlier uncommitted audit work was preserved and extended. This is a skill library, not an application with a screen or live save endpoint: the two invocation examples in the request were treated as usage examples and converted into stronger guidance, not reported as an application bug fix.

## Verdict: NEEDS WORK for behavioral production readiness

The collection now has seven focused original skills with metadata, scope, workflows, examples/evaluation criteria, and progressive references. It defines concrete production-conscious checks; it does not demonstrate bug-free or fully secure software. Scenario definitions and structural validation cannot establish reliable model behavior without actual fixture runs.

## Research scope and results

The [catalogue](../research/ui-skills-top-100.md) and [JSON](../research/ui-skills-top-100.json) preserve the first 100 skill links in the default [UI Skills directory](https://www.ui-skills.com/skills) document order. No numerical popularity or quality rank was exposed. IDs 22–121, including authors and aliases, were captured without resorting. [The order snapshot](../research/directory-order.json) is retained separately for regression checks.

- 100 entries extracted; 96 individual detail pages accessed.
- 99 original source files accessed through public GitHub trees/raw content, including current upstream reference modules where skill layouts changed. audit-and-fix has a readable directory mirror but no exact current source under that name.
- Detail pages unavailable: audit by raphaelsalaja, badge-trail, balise-affinity, and balise-idea. Original sources were recovered; their descriptions are explicitly attributed to the directory listing. Missing categories/installation information remain empty rather than invented.
- Decisions: **0 ADOPT, 20 ADAPT, 51 REFERENCE, 29 SKIP**.
- Inspection was bounded: original file metadata/headings/relative resources/licenses were parsed, directory workflows were triaged, and focused excerpts of all 20 ADAPT sources were read. At most two linked local text supports per source were fetched. Upstream runtimes, executables, every supporting asset, commit-age claims, and complete upstream security audits were not tested.

The first 100 are heavily weighted toward alphabetically early visual/motion topics. API design, quality, orchestration, writing, and research/handoff workflows were evaluated where represented. No later popular skill was substituted. Additional official engineering sources are disclosed in the [integration map](../research/integration-map.md), not counted as directory entries.

## Integrated changes

New skills: product-engineering-orchestrator, product-requirements, backend-data-integrity, application-security-review, release-readiness. Each addresses a separate missing task and has concise evaluation scenarios. Existing design and evidence-first-debugging are retained and improved. There are seven integrated skills, not 100.

Design additions cover content stress, RTL/localized messages, real font/data behavior, stale/offline/permission states, consequential choices, async-write boundaries, canceled motion, gesture/device evidence, and measured performance/alignment. Existing identity, components/tokens, scope limits, and useful guides remain intact. Debugging now distinguishes duplicate requests from duplicate persisted writes and requires checking retry recovery and server idempotency.

Requirements/API/security/release guidance draws on current official references matching actual project versions. It addresses server authorization/RBAC/tenant ownership, persistent constraints, transaction/concurrency behavior, migration/rollback, threat boundaries, meaningful tests, optional SonarQube evidence, CI/recovery/monitoring, and proportional handoffs. No infrastructure, scanner, paid API, or companion tool was introduced.

## Licensing

All integrated text and examples were written originally. No upstream instruction files, code, images, fonts, or demos were imported. Original content retains the unchanged root MIT license. MIT/Apache license observations support source selection but do not relicense linked assets or every subdirectory.

blueprint-animation uses **CC BY-NC 4.0** and remains research-only. No ancestor license file was verified for several AccessLint, edenspiekermann, and writing candidates; these were not imported. No legal-compliance or blanket redistribution guarantee is claimed. See per-entry evidence and the integration map.

## Validation record

Executed checks:

- `python research/inspect_sources.py` and `python research/build_catalogue.py` completed. Original source access: 96 `SKILL.md` files and three current reference modules; 90 supporting text resources accessed; 94 entries had an accessible ancestor license file. One original source remained unavailable by its listed name.
- `python scripts/validate_repository.py` passed: seven skill definitions, 100 ordered catalogue entries, ten evaluation dimensions per entry, source hashes, ADAPT license observations and local targets, README accuracy, no duplicate catalogue identities/identical entrypoints, and 75 local Markdown links.
- Bundled skill-creator `quick_validate.py` checks passed for all seven skills. Entrypoints range from 265 to 500 whitespace-separated words; this is not a model-token measurement.
- Negative tests in an isolated temporary copy confirmed detection of catalogue reordering, source-access claims without hashes, malformed skill names, and broken local links. No original repository files were changed by those probes.
- A fresh temporary-project installation using `npx --yes skills add D:/aman/no-ai-slop-skills --skill '*' -a codex --copy -y` succeeded for all seven skills. SHA-256 comparisons confirmed all 26 installed skill files matched source. This proves packaging for that target, not agent execution behavior. No global skill installation was performed.
- Reviewed tracked diffs and the full untracked file inventory. `git diff --check` passed, the root license is unchanged, and `HEAD` remains `fb6546e`. No application suite or SonarQube analysis was run or claimed.

Research scripts accessed public sources without executing upstream code. Source bodies are cached in the OS temporary directory, outside the checkout; only metadata, bounded evidence, and judgments are retained in the catalogue. The scripts use an external snapshot cache by default; `inspect_sources.py --refresh` re-fetches current source URLs. Re-extracting a changed directory order remains a separate reviewed action.

## Remaining release gates

Execute the existing five UI scenarios and the debugging fixtures against runnable disposable apps. Execute the new skills' criteria against representative requirements, tenant API/database, security, routing, and release fixtures. Retain actual prompts, agent/skill versions, diffs, commands/results, rendered evidence where relevant, and failures. Fix demonstrated defects and rerun affected cases. Scenario definitions are not marked PASS by this audit.

The source repository has no actual application server or UI to secure, render, or debug. Installation packaging can be checked, but Codex/Claude Code/Cursor task effectiveness and real deployment controls remain unverified. The research sample is a dated snapshot; source HEAD URLs can change, so hashes and access limits are part of the evidence.
