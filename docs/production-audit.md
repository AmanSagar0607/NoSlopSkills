# Production-readiness audit

Date: 2026-12-11. Scope: local NoSlopSkills collection at starting commit `fb6546e`, its README, license, design skill entrypoint, and all seven supporting documents. Initial working tree was clean. No commits, pushes, or publication performed during this audit.

This is the earlier two-skill audit record. Current collection results are in the [Phase 8 audit](phase-8-audit.md).

## Verdict: NEEDS WORK

The instruction packages pass structural and installation checks. Behavioral production readiness is not yet demonstrated: the five design scenarios and three debugging scenarios are defined and reviewed, but have not been executed against runnable fixtures. Do not present packaging success as evidence that agents reliably produce correct interfaces. The remaining release gate is recorded below.

## Problems discovered and corrections

| Original weakness | Correction |
| --- | --- |
| No behavioral scenarios; metadata validation was the only concrete skill check | Added a gate-based design evaluation with five realistic tasks, fixtures, expected behavior, failure conditions, and observable criteria. |
| Visual review named mobile/desktop but omitted tablet and intermediate breakpoints | Added three viewport families, before/after comparison, affected states, and route/size evidence. |
| “Verify contrast” and accessible feedback were insufficiently operational | Added measured thresholds with primary W3C references, native-first ARIA guidance, image alternatives, dynamic feedback, and focus handling. |
| Screenshot/source inspection could be mistaken for full verification | Explicitly separated appearance, interaction, and assistive-technology evidence, with an unavailable-browser procedure. |
| Description mixed frontend discovery with optional productivity modes | Focused discovery metadata on creation, improvement, responsive work, and audits; optional modes remain on-demand references. |
| Useful bug verification guidance was confined to UI work | Added a single distinct, dependency-free debugging skill with scoped implementation/investigation behavior and evaluation examples. |
| README lacked evaluation links and verification limits | Added two real skill entries, source links, local versus published installation, invocation, evaluations, and client-testing limits. Preserved identity and principles. |

Preserved existing purpose-based aesthetics, framework choice, design-system reuse, audit-only behavior, functionality safeguards, and all optional work modes. No full rewrite, new runtime framework, paid service, or third-party content import.

## Files

Modified:

- [README](../README.md)
- [Design entrypoint](../skills/aman-sagar-design-rules/SKILL.md)
- [Interaction guide](../skills/aman-sagar-design-rules/references/interaction-and-motion.md)
- [Final review](../skills/aman-sagar-design-rules/references/review-checklist.md)

Created:

- [Discovery matrix](skill-discovery.md)
- This audit
- [Design evaluation](../skills/aman-sagar-design-rules/evals/eval.md)
- [Five design scenarios](../skills/aman-sagar-design-rules/evals/scenarios.md)
- [Debugging entrypoint](../skills/evidence-first-debugging/SKILL.md)
- [Debugging evaluations/examples](../skills/evidence-first-debugging/evals/eval.md)

Removed: none. Root MIT license unchanged.

## Validation evidence

- **Metadata:** ran the bundled skill-creator `quick_validate.py` for both skills; both returned “Skill is valid!” Additional YAML/name checks confirmed required nonempty descriptions, allowed fields, folder/name match, length limits, and MIT metadata against the [current specification](https://agentskills.io/specification).
- **Structure:** programmatically confirmed all original eight design files remain and both evaluation files exist. Both skills have self-contained relative references.
- **CLI discovery:** `npx --yes skills add ./ --list` returned both local skills. The first sandbox attempt could not reach npm; the elevated retry succeeded. No skill installation occurred in the source repository.
- **Installation:** ran `npx --yes skills add D:/aman/no-ai-slop-skills --skill aman-sagar-design-rules evidence-first-debugging -a codex --copy -y` from a fresh temporary project. Exit code 0; both installed under that project's `.agents/skills/`. Compared all 12 copied skill files against the sources by SHA-256; all matched. This verifies packaging for the Codex target, not agent behavior.
- **Published URL:** `npx --yes skills add https://github.com/AmanSagar0607/NoSlopSkills --list` succeeded and found the previously published design skill. The new debugging skill and audit improvements remain local, so do not expect them from the remote command yet.
- **README:** programmatically compared skill-table entries with actual local `SKILL.md` files; both match.
- **Context size:** measured design entrypoint at 42 lines / 449 whitespace-separated words; debugging at 36 lines / 462 words. These are word counts, not tokenizer measurements. Evaluations and research reports are not loaded for routine task execution.
- **Evaluation review:** checked the five core design tasks against scope, data truth, behavior, accessibility, responsive layout, design, reporting honesty, and code discipline. Each has independent failure conditions and observable outcomes. Reviewed audit-only, backend-only, brand-preservation, and unavailable-browser probes. This was rubric review, not an agent execution pass.
- **Diff:** reviewed tracked changes and new authored files for scope, repetition, and conflicting instructions. `git diff --check` passed. No project application or unrelated test suite exists here to run; no such suite was claimed as passed.

- **Internal links and inventory:** checked 27 local Markdown links across all 15 Markdown files; every target exists inside the repository. Checked for unfinished scaffold placeholders and NUL bytes; none found. Final inventory contains four modified files and six new files, no removals. `HEAD` remains `fb6546e`.

## Remaining release gate

Run the five design scenarios and three debugging examples in disposable runnable fixtures; retain the inputs, skill/agent revision, diffs, rendered evidence, actual commands/results, and per-gate verdicts. A fixture or tooling setup failure is UNVERIFIED. Correct any observed failures, then rerun affected cases. No score or pass is assigned to scenarios not executed.

The CLI installation target was tested; Codex's actual invocation/behavior and Claude Code/Cursor execution were not. The local Node version was `v22.16.0` and npm `11.4.2`; the commands above succeeded here, but use the CLI's current documented runtime requirements for supported environments rather than treating this older runtime result as a support guarantee. External research is bounded by the accessible sources and limitations in the discovery report.

## Install and invoke

Current local revision, from the repository root:

```bash
npx skills add ./ --skill aman-sagar-design-rules evidence-first-debugging -a codex
```

Currently published design skill:

```bash
npx skills add https://github.com/AmanSagar0607/NoSlopSkills --skill aman-sagar-design-rules -a codex
```

In Codex after installation:

```text
$aman-sagar-design-rules Improve this settings screen while preserving its behavior.
$aman-sagar-design-rules Audit this dashboard without editing.
$evidence-first-debugging Fix duplicate saves when the network response is slow.
```
