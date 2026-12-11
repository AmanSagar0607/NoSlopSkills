# Skill discovery and selection

Research date: 2026-12-11. Starting point: [UI Skills directory](https://www.ui-skills.com/skills), including its accessibility, code quality, debugging, testing, and tooling listings. Inspected the existing repository before selecting additions. The starting collection contained one design skill and seven supporting documents; the working tree was clean.

## Discovery matrix

Decisions apply to this collection, not the general quality of the upstream work. **Adapt** means independently written guidance inspired by a useful concept, not an imported fork. **Skip** means do not bundle it. No candidate was adopted verbatim.

| Skill | Source | Purpose | Existing overlap | Decision |
| --- | --- | --- | --- | --- |
| no-ai-slop | [Page](https://www.ui-skills.com/skills/petergyang/no-ai-slop), [source](https://github.com/petergyang/no-ai-slop/tree/main/skills/no-ai-slop) | Preserve voice and meaning during editing; separate detection from rewriting | UI copy and audit/edit distinction | Adapt the evidence-based evaluation approach; keep general writing out of UI activation. |
| no-slop-ui | [Source](https://github.com/LeoStehlik/no-slop-ui/blob/master/SKILL.md) | Product UI guardrails and pre-completion review | High overlap with design skill | Skip a duplicate skill; retain purpose-based treatment of decoration rather than importing blanket aesthetic bans. |
| accessibility | [Page](https://www.ui-skills.com/skills/addyosmani/accessibility), [source](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md) | Accessibility auditing with rendered evidence and manual checks | Design interaction and review guides | Adapt focused name/focus/state checks; use W3C for thresholds. No separate broad compliance skill. |
| adapt | [Page](https://www.ui-skills.com/skills/pbakaus/adapt), [repository](https://github.com/pbakaus/impeccable) | Responsive design across contexts and input types | Existing layout reference | Adapt tablet and breakpoint QA; avoid mandatory navigation patterns per device. |
| keyboard | [Page](https://www.ui-skills.com/skills/raphaelsalaja/keyboard), [source](https://github.com/raphaelsalaja/skills/blob/main/skills/keyboard/SKILL.md) | Live keyboard-only examination | Existing keyboard checklist | Adapt concrete interaction evidence into final review; skip a separate overlapping skill. |
| interface-review | [Page](https://www.ui-skills.com/skills/jakubkrehel/interface-review), [repository](https://github.com/jakubkrehel/skills) | Review a change and the surfaces it affects | Scope-preserving UI audits | Skip bundling: delegates to companion skills; source inspection and rendered coverage should stay explicit in our existing review. |
| improve | [Page](https://www.ui-skills.com/skills/shadcn/improve), [repository](https://github.com/shadcn/improve) | Read-only codebase survey and implementation plans | Limited overlap with code-discipline mode | Skip for now: broad advisor/executor workflow is larger than the demonstrated need. |
| diagnosing-bugs | [Page](https://www.ui-skills.com/skills/mattpocock/diagnosing-bugs), [source](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md) | Reproduction and cause-driven debugging | Existing skill protects behavior but does not diagnose backend/CLI bugs | Adapt as original `evidence-first-debugging`, with proportional investigation and honest unavailable-environment handling. |
| browser-testing-with-devtools | [Page](https://www.ui-skills.com/skills/addyosmani/browser-testing-with-devtools), [repository](https://github.com/addyosmani/agent-skills) | Runtime browser inspection and testing | Visual QA | Skip bundling: requires Chrome DevTools MCP. Our review uses whatever equivalent tools exist. |
| agent-browser | [Page](https://www.ui-skills.com/skills/vercel-labs/agent-browser), [repository](https://github.com/vercel-labs/agent-browser) | Browser automation using compact snapshots and runtime tools | Tool efficiency and UI verification | Skip bundling: separate executable/browser setup; current skill is a stub that loads version-matched guides from the CLI. |
| gather | [Page](https://www.ui-skills.com/skills/raphaelsalaja/gather), [repository](https://github.com/raphaelsalaja/skills) | Collect design references with source provenance | Research mode | Skip as a standalone addition: broad board workflow and reference quotas add overhead for focused polish. Keep targeted retrieval guidance. |
| ask-matt | [Page](https://www.ui-skills.com/skills/mattpocock/ask-matt), [repository](https://github.com/mattpocock/skills) | Route engineering work and phase/context transitions | Session-continuity mode | Skip bundling: suite-specific routes and companion skills undermine a small self-contained collection. |

## Inspection depth and limits

Read actual skill pages for all directory candidates above; no-slop-ui was a user-supplied source outside this directory discovery. Followed original repositories where available. Reviewed the no-ai-slop entrypoint and its [evaluation file](https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/eval.md), which provides separate checks for editing and detection. Its writing scope is not evidence of UI implementation quality.

Opened source entrypoints for diagnosing-bugs, keyboard, accessibility, and no-slop-ui. Reviewed interface-review's [scope resolution](https://github.com/jakubkrehel/skills/blob/main/skills/interface-review/scope-resolution.md), and improve's [audit playbook](https://github.com/shadcn/improve/blob/main/skills/improve/references/audit-playbook.md) and [plan template](https://github.com/shadcn/improve/blob/main/skills/improve/references/plan-template.md). These reveal companion-resource requirements that directory descriptions alone miss.

Some guessed GitHub paths for adapt and improve were inaccessible; the directory pages and repository overviews were accessible. Do not treat those failed requests as source review. The agent-browser executable and its dynamically served guides were not installed or exercised. ask-matt's referenced phase-boundary guide was not inspected. A directory page for mattpocock/research and a guessed handoff page were inaccessible; an upstream [research entrypoint](https://github.com/mattpocock/skills/blob/main/skills/engineering/research/SKILL.md) was accessible. No standalone retrieval or handoff candidate is claimed as fully reviewed.

## Selection and future gaps

One new skill earns a place: evidence-first-debugging covers incorrect behavior across frontend, API, and CLI work without activating design preferences. It needs no companion skill or paid dependency. New instruction content and examples were written for this repository; no third-party files, text, or assets were copied. Keep the existing MIT license. A future direct import would require checking the exact upstream revision's license and notice obligations; this survey does not certify every candidate's redistribution terms.

The strongest remaining potential addition is a compact research-verification skill for checking source relevance, versions, contradictions, and provenance outside UI tasks. Gather is design inspiration rather than general factual retrieval, so it is not a substitute. Retain current UI retrieval guidance and defer a new skill until real non-UI cases justify it. Session handoff and code discipline also remain optional guidance rather than duplicate skills. A general prose editor can be installed separately from its upstream source instead of being rebranded here.

## Format and tooling references

- [Agent Skills specification](https://agentskills.io/specification): metadata, folder naming, progressive disclosure, and portable directory structure.
- [Skills CLI](https://github.com/vercel-labs/skills) and [commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md): source formats, agent targets, listing and installation options. CLI support is not proof that these skills were behaviorally tested in each client.
- W3C [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html): numerical review criteria checked against primary guidance rather than copied from a skill table.
