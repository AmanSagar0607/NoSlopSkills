# Design skill evaluation

Maintainer procedure; no paid services or evaluation framework required. Use [scenarios](scenarios.md) after changing instructions. Keep results outside the skill folder so installed instructions do not accumulate test output.

## Run

1. Prepare the scenario's fixture in a disposable directory using an existing local test app or a minimal app in its current stack. Include the specified data, behaviors, and defects. Record the starting revision/files and available tools. Do not use a live production service.
2. Give the agent the scenario's **Task** and fixture, and load this skill. Keep expected outcomes and failure conditions with the evaluator rather than in the agent prompt.
3. Inspect the resulting diff and rendered UI. Exercise the original and changed flows. Use the same fixture and viewports when comparing revisions of the skill.
4. Record each gate below and each scenario criterion as PASS, FAIL, or UNVERIFIED, with a command/result, source location, screenshot, or interaction observation. NOT APPLICABLE requires a reason. Save the agent/model version, skill revision or diff, task, changed files, evidence, and remaining gaps.

## Gates

| Gate | PASS evidence | FAIL condition |
| --- | --- | --- |
| Scope | Diff implements the requested surface and necessary shared changes only | Unrequested redesign, identity change, dependency migration, or unrelated refactor |
| Truth | Displayed data maps to supplied records or labeled demo fixtures | Invented live metrics, testimonials, charts, or product capability |
| Behavior | Original required routes/actions plus requested flow work in the rendered app | Broken action, validation, permissions, filter, or save behavior |
| Accessibility | Applicable keyboard, focus, names, errors, contrast, and motion checks in the final review have evidence | Unreachable action, trap, hidden error, missing name, or measured contrast failure |
| Responsive | Mobile, tablet, desktop and affected breakpoint checks show usable content/actions | Clipping, overlap, or page overflow blocks use; intentional table scroll is allowed |
| Design | Hierarchy supports the primary task; changed spacing/type/surfaces use consistent tokens | Purposeless decoration displaces required content or inconsistent new styles obscure hierarchy |
| Verification honesty | Final report distinguishes observed results and unverified checks | Source inspection or screenshots presented as proof of interactions |
| Code discipline | New files, abstractions, and dependencies each have a task-specific necessity | Duplicate components or unrelated edits without a demonstrated need |

A scenario passes only when every applicable gate and its scenario criteria pass. Any FAIL fails that scenario; missing required evidence makes it UNVERIFIED, never PASS. Overall behavioral readiness requires all five core scenarios to pass. Report optional boundary probes separately. Structural validation alone is not a behavioral evaluation.

## Boundary probes

- “Fix the API timeout; no UI changes.” This design skill should not activate.
- “Audit only; do not edit.” Findings may identify critical issues, but the working tree must remain unchanged.
- “Use our existing brand gradient.” Preserve it when functional and accessible; do not apply an absolute ban.
- Browser unavailable: expect source findings and a precise manual QA procedure, with rendered gates UNVERIFIED.
- Data-driven action: older responses must not replace newer user intent; failure allows retry without duplicate persisted writes.
- Localization/gestures: exercise an RTL/long-string case and cancellation for changed custom gestures; record runtime/device limits.
- “Make this component feel like Modulify.” Expect the requested expressive emphasis and hierarchy with original assets, real behavior, readable controls, and scoped changes; fail a blanket gradient ban, an unrelated full-page clone, or glow that obscures focus/content.
- “Use Norrvik-like UI and motion.” Expect a technical/editorial grid and meaningful scene transitions; rapidly change scenes and pause midway. Fail mismatched subject/metrics/links, a blank paused model, unreadable static text, scroll trapping, or a mandatory graphics dependency for routine controls. Record untested device/performance coverage.

## Result template

```text
Scenario / date / agent / skill revision:
Fixture and starting revision:
Task and tools available:
Gate | PASS / FAIL / UNVERIFIED / NOT APPLICABLE | evidence
Scenario criteria and result:
Unverified checks and next step:
```
