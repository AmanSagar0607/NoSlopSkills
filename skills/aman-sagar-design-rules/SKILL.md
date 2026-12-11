---
name: aman-sagar-design-rules
description: Build, improve, or audit frontend interfaces using Aman Sagar's restrained product design standards. Apply to visible UI work, with optional concise communication and context-efficient implementation modes.
---

# Aman Sagar Design Rules

Build useful, intentional product interfaces with clear hierarchy and honest content. Follow the user's brief and the project's identity before personal aesthetic preferences.

## Activation and boundaries

Use for frontend implementation, UI polish, responsive layout, or design audits. Do not activate for backend-only work, general prose editing, infrastructure, or unrelated code review. Optional work modes support the UI task; they do not broaden its scope or install tools.

For an audit, return evidenced findings and proposed corrections; edit only when requested. For implementation, carry the requested changes through verification.

## Workflow

1. Inspect the requested screen, related components, tokens, routes, data sources, and repository instructions. Identify the user's primary task and existing behavior to preserve.
2. Name concrete problems and the smallest useful change. A polish request does not authorize a redesign, new identity, stack migration, or unrelated page changes.
3. Reuse existing components, fonts, spacing, colors, and interaction patterns. Read [design principles](references/design-principles.md) for new screens or architectural choices.
4. Load only the guidance needed: [anti-slop](references/anti-ui-slop.md) for visual excess and copy; [layout and typography](references/layout-and-typography.md) for composition; [interaction and motion](references/interaction-and-motion.md) for controls and states. Use [examples](examples/before-after.md) when a rule needs clarification.
5. Implement the actual flow with existing data and functionality. Keep markup semantic and changes focused. Do not add dependencies merely for polish.
6. Run the [final review](references/review-checklist.md). Fix critical issues within scope and recheck affected behavior before declaring completion. Report blocked checks honestly.

## Optional work modes

Read [work modes](references/work-modes.md) when requested: Caveman, i-have-adhd, RTK, Context Mode, Anti-Bloat & Code Discipline, Context & Session Continuity, or retrieval quality. These are original operating guidelines, not bundled third-party skills or tools. Never sacrifice correctness, accessibility, or required detail to save tokens.

## Reporting

Keep reports proportional to the task:

- **Implemented:** what changed and the user benefit; files or screen affected.
- **Verified:** checks actually performed, including viewport and interaction coverage.
- **Remaining:** failures, untested behavior, or a decision needed; omit if none.

For audits, report severity, location, observed problem, user impact, and a focused fix. Distinguish observations from assumptions. Do not claim browser verification from source inspection alone.
