---
name: application-security-review
description: Threat-model or review application security for a requested feature, API, authentication flow, or data boundary. Use for explicit security work and secure implementation requests, not routine visual polish or a claim of compliance from scans alone.
license: MIT
---

# Application security review

Establish the authorized scope, stack/version, exposed entrypoints, assets, actors, trust boundaries, and sensitive data. Inspect current controls before suggesting replacements. Model realistic abuse and trace how untrusted input reaches a privileged action or sensitive output.

## Review and correct

Read [control checks](references/control-checks.md) for relevant surfaces only. Prioritize exploitable failures and business impact over generic checklists. Use current official framework guidance and applicable [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) requirements; record the version and requirement IDs actually evaluated. Do not call this checklist a complete ASVS assessment.

For each finding record severity, source location, attacker prerequisites, affected data/action, evidence, and focused remediation. Separate demonstrated behavior, source-supported risk, and untested hypothesis. Investigate a plausible exploit path before treating a suspicious function or scanner alert as a confirmed vulnerability.

For review-only tasks, leave source unchanged. For requested fixes, preserve the product contract and existing work, add a meaningful negative regression check where feasible, and rerun affected legitimate flows. Do not expose secrets in findings or fixtures; reference credential type/location and handle rotation through the authorized workflow.

Test locally or in an explicitly authorized test environment. This skill does not authorize probing unrelated systems, changing production data, installing scanners, or bypassing access controls.

## Evidence and completion

Show what was examined, exact checks/results, failures, exclusions, and residual risks. A dependency scan, static analysis score, or hidden frontend action does not establish server authorization or comprehensive security. Unavailable tools/access leave specific checks UNVERIFIED. Never promise a secure or bug-free product from these instructions.

Maintainer scenarios: [evals/eval.md](evals/eval.md).
