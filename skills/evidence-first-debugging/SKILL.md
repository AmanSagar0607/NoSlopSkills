---
name: evidence-first-debugging
description: Diagnose and fix a reported software bug or regression using a reproducible symptom, focused evidence, and before/after verification. Use for incorrect behavior, failing tests, or unexplained runtime errors; not visual polish, feature design, or broad code audits.
license: MIT
---

# Evidence-first debugging

Turn a reported failure into a checked correction. Use the existing project's tools; no mandatory package, agent, service, or framework.

For investigation-only requests, report evidence and proposed corrections without editing source. Fix requests authorize focused implementation, not deployment or unrelated refactoring.

## Establish the failure

Inspect the working diff and relevant project instructions before editing. Preserve unrelated work. Identify the expected behavior, actual symptom, affected input/environment, and last known good state when available.

Try the smallest safe reproduction that reaches the reported behavior: an existing failing test, local request, CLI input, or browser flow. Record the command or steps and actual result. A setup failure is not reproduction of the bug. Redact credentials and personal data from captured evidence.

If reproduction is unavailable, continue useful source/trace analysis but label conclusions as hypotheses. Request only the missing artifact or access needed; do not call a speculative patch verified. Do not replay state-changing production requests or alter shared data without authorization.

## Find and correct the cause

- Trace the failing input through its caller, implementation, and state/data boundary. Search exact error text and symbols before broad scans.
- Form a falsifiable explanation from the evidence. Choose a probe that distinguishes it from plausible alternatives; investigate alternatives when the first explanation fails. Do not require a quota of hypotheses for an obvious defect.
- Change one relevant variable at a time. Prefer existing logs, debugger, or focused instrumentation over dumping full requests or environments. For intermittent failures, record attempts and failure frequency; one clean run is weak evidence.
- Fix the cause at the appropriate boundary. Preserve the public contract, validation, permissions, and supported callers. Avoid catch-and-ignore patches, unrelated cleanup, new abstractions, and dependency changes without necessity.

For duplicate saves, count requests and persisted writes separately. Check repeated event handlers, pending-state races, retries, and server uniqueness/idempotency before choosing a fix. Verify failed-save retry; a disabled button alone does not prove writes are deduplicated across clients.

## Verify and finish

Re-run the original reproduction and a relevant neighboring/negative case. A meaningful regression test should fail on the original defect and pass on the fix; add one when a stable seam exists and maintenance value warrants it. Run focused existing checks, expanding only when the change or failures justify it.

Remove temporary instrumentation introduced by this task; retain useful pre-existing diagnostics. Review the final diff for unintended changes and secrets. If the environment blocks the original repro, name the exact gap and provide repeatable verification steps instead of claiming resolution.

Report: observed cause (or remaining hypothesis), focused correction, exact checks/results, and limitations. Never treat command success alone as proof that the user's symptom is fixed.

For maintainer examples and pass/fail criteria, read [evals/eval.md](evals/eval.md) when evaluating this skill.
