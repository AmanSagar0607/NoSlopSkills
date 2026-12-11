---
name: aman-sagar-design-rules
description: Create frontend UI, improve existing screens, or audit interface design using Aman Sagar's product design standards. Use for UI implementation, visual polish, responsive layout, and design reviews; preserve existing behavior and verify rendered results.
license: MIT
---

# Aman Sagar Design Rules

Build useful, intentional product interfaces with clear hierarchy and honest content. Follow the user's brief and the project's identity before personal aesthetic preferences.

## Activation and boundaries

Use for frontend implementation, UI polish, responsive layout, or design audits. Do not activate for backend-only work, general prose editing, infrastructure, or unrelated code review. Optional work modes support the UI task; they do not broaden its scope or install tools.

For an audit, return evidenced findings and proposed corrections; edit only when requested. For implementation, carry the requested changes through verification.

## Workflow

1. Inspect the requested screen, related components, tokens, routes, data sources, and repository instructions. Identify the user's primary task and existing behavior to preserve. For new UI, establish the primary action, content/data contract, and required states; use an honest empty state when data is absent.
2. Name concrete problems and the smallest useful change. A polish request does not authorize a redesign, new identity, stack migration, or unrelated page changes.
3. Reuse existing components, fonts, spacing, colors, and interaction patterns. Read [design principles](references/design-principles.md) for new screens or architectural choices.
4. Load only the guidance needed: [anti-slop](references/anti-ui-slop.md) for visual excess and copy; [layout and typography](references/layout-and-typography.md) for composition; [interaction and motion](references/interaction-and-motion.md) for controls and states. Use [examples](examples/before-after.md) when a rule needs clarification.
5. Implement the actual flow with existing data and functionality. Keep markup semantic and changes focused. Do not add dependencies merely for polish.
6. Run the [final review](references/review-checklist.md), including actual rendered inspection when tools and the app are available. Fix critical issues within scope and recheck affected behavior before declaring completion. Report blocked checks honestly.

## Optional work modes

Read [work modes](references/work-modes.md) when requested: Caveman, i-have-adhd, RTK, Context Mode, Anti-Bloat & Code Discipline, Context & Session Continuity, or retrieval quality. These are original operating guidelines, not bundled third-party skills or tools. Never sacrifice correctness, accessibility, or required detail to save tokens.

For changes to data-driven controls, saves, or consequential actions, read [frontend integrity](references/frontend-integrity.md). Visual quality does not establish server permissions, persistence, or security.

When the user requests Modulify-like components, read the [optional Modulify-inspired direction](references/modulify-inspired.md): expressive emphasis with quiet working surfaces, adapted to the current product.

For Norrvik-like technical/editorial interfaces and scene-based motion, read the [optional Norrvik-inspired direction](references/norrvik-inspired.md), including coherent scenes, scroll narratives, pause behavior, and static fallbacks.

## Reporting

Keep reports proportional to the task:

- **Implemented:** what changed and the user benefit; files or screen affected.
- **Verified:** checks actually performed, including viewport and interaction coverage.
- **Remaining:** failures, untested behavior, or a decision needed; omit if none.

For audits, report severity, location, observed problem, user impact, and a focused fix. Distinguish observations from assumptions. Do not claim browser verification from source inspection alone.

## Maintainer evaluation

When testing or changing this skill, use [evals/eval.md](evals/eval.md). These scenarios are maintainer checks, not extra work for every UI task.
