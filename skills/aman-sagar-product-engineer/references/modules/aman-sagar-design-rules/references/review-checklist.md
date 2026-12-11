# Mandatory final review

Evaluate every item relevant to the changed UI. Record pass, fail, or unverified with evidence; mark not applicable only with a reason. A source-only audit cannot establish rendered behavior.

- [ ] Composition feels intentional and supports the user's actual task.
- [ ] Hierarchy makes important content and the primary action clear.
- [ ] Spacing and alignment follow a coherent system.
- [ ] Typography is readable and consistent.
- [ ] Color, borders, radii, and surfaces fit the existing identity.
- [ ] Containers group meaningful content without redundant nesting.
- [ ] Generic visual patterns and empty copy have been removed where purposeless.
- [ ] Data and product claims have real sources or explicit demo labels.
- [ ] Controls have applicable interaction, loading, empty, error, and disabled states.
- [ ] Data-driven actions preserve valid outcomes during retry, stale responses, and applicable offline/permission states; consequential choices explain real effects.
- [ ] Layout works on mobile, tablet, and desktop, with long content and zoom considered.
- [ ] Keyboard navigation, visible focus, semantic names, and contrast are preserved.
- [ ] Reduced-motion behavior works where animation changed.
- [ ] Existing functionality, data flow, and relevant permissions remain intact.
- [ ] Diff contains only requested changes and necessary supporting edits.

## Rendered verification

When the app and tools are available, inspect the actual rendered UI at mobile, tablet, and desktop sizes (for example 375, 768, and 1440 CSS px wide; adapt to the project's supported range). Check intermediate widths near changed breakpoints. Capture or inspect each view, including below-fold content, and record the route, dimensions, relevant state, and observation. Compare against a before view for existing UI changes.

Exercise the primary action and applicable pending, empty, failure, and success states. Tab through affected controls and operate them with the keyboard; check focus visibility and return from overlays. A static screenshot verifies appearance, not interaction or screen-reader behavior. Use available DOM/accessibility inspection and manual interaction for those checks. Inspect relevant console/network failures when a flow fails.

Where changed content warrants it, include long unbroken values, missing data, numeric extremes, mixed scripts, translated labels, and RTL. For custom gestures, exercise pointer/touch cancellation and page-scroll coexistence. Identify the tested browser engine and whether touch input was synthesized or used on hardware; a resized Chromium viewport is not proof of Safari/device behavior. Use geometry measurements to investigate an alignment claim when visual inspection is inconclusive.

Measure contrast with available tools: ordinary text generally needs 4.5:1, large text 3:1 (24 CSS px or about 18.7 CSS px bold), and required component boundaries/state indicators 3:1 against adjacent colors. Account for applicable exceptions; do not infer ratios by eye. Check 200% zoom, meaningful alternatives for images, and status that does not rely solely on color. Automated audit scores alone do not establish accessibility conformance.

Contrast references: [W3C text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

If rendered access is unavailable, inspect source and available screenshots, run relevant existing checks, and list the exact routes, sizes, and interactions still unverified. Provide a short manual reproduction/check procedure. Do not label the UI visually verified or production-ready while a critical flow remains unverified.

Run focused existing checks appropriate to the change; do not run an unrelated full suite or add tests that merely mirror styling.

Fix critical issues such as inaccessible primary actions, broken submission, hidden errors, or mobile overflow that prevents use. Recheck the affected flow after fixing. If access or tooling blocks verification, state the limitation and do not report that check as passed. For audit-only requests, report critical findings without silently editing.
