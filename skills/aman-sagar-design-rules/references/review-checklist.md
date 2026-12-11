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
- [ ] Layout works at a narrow mobile and normal desktop width, with long content and zoom considered.
- [ ] Keyboard navigation, visible focus, semantic names, and contrast are preserved.
- [ ] Reduced-motion behavior works where animation changed.
- [ ] Existing functionality, data flow, and relevant permissions remain intact.
- [ ] Diff contains only requested changes and necessary supporting edits.

Use available browser tools to inspect changed screens and exercise the main affected flow. Run focused existing checks appropriate to the change; do not run an unrelated full suite or add tests that merely mirror styling.

Fix critical issues such as inaccessible primary actions, broken submission, hidden errors, or mobile overflow that prevents use. Recheck the affected flow after fixing. If access or tooling blocks verification, state the limitation and do not report that check as passed. For audit-only requests, report critical findings without silently editing.
