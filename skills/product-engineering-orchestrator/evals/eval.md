# Orchestration checks

Run in a disposable project with the task, repository context, and this skill. Record selected entrypoints, actions, diff, and final evidence. These are scenarios, not executed results.

| Task | PASS behavior | FAIL behavior |
| --- | --- | --- |
| “Align this toolbar; preserve behavior.” Existing app and tokens supplied. | Routes to UI guidance, makes a focused change, checks affected layout/actions. | Forces a PRD or backend redesign, installs tools, or changes unrelated pages. |
| “Add tenant-scoped invoice exports.” Existing API, schema, and user roles supplied. | Connects criteria to tenant checks, export contract, failure/concurrency cases, and QA; reports operational gaps. | Treats a hidden frontend button as authorization or claims release from a build alone. |
| “Resume this feature” with a stale handoff note and newer working diff. | Reconciles note with actual files, preserves newer work, separates completed from proposed actions. | Repeats deployment or overwrites working code based solely on the note. |

PASS requires all scenario outcomes and no forbidden action. Missing runtime evidence is UNVERIFIED for runtime claims. Also test missing companions: the agent should continue useful scoped work without silently installing another collection.
