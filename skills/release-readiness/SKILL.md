---
name: release-readiness
description: Assess a product change's test evidence, quality gates, migration safety, and operational readiness before release. Use for release reviews and production-readiness requests; it prepares and verifies evidence without authorizing deployment.
license: MIT
---

# Release readiness

Assess a concrete revision, environment, and release scope. Inspect project build/test commands, CI configuration, acceptance criteria, changed dependencies, and existing working changes. Do not equate a successful local build with production readiness.

## Check proportionally

Map important requirements and risks to evidence. Run focused existing type/lint, unit, integration, API, database, browser, accessibility, regression, and performance checks where they exercise affected behavior. Include negative permissions and recovery paths. Expand only when changes or failures justify it; avoid a new framework or arbitrary coverage percentage.

Read [release gates](references/release-gates.md) for deployment-impacting work. Reuse configured static/dependency analysis. If SonarQube is available, record the actual revision, analysis, configured gate, and result; otherwise state that it was not run. A scanner score does not replace functional or security checks.

## Verdict

Use READY, NEEDS WORK, or NOT ASSESSABLE for the stated scope, with gate results PASS, FAIL, UNVERIFIED, or NOT APPLICABLE plus reasons. Critical failures and unverified critical paths prevent READY. Avoid declaring unrelated parts of the product audited.

Report revision/environment, delivered behavior, executed checks, unresolved risk/owner, and release or recovery prerequisites. Deployment, promotion, migrations on shared data, and other external changes still require authorization from the task; a readiness review grants none.

References: [SonarQube quality gates](https://docs.sonarsource.com/sonarqube-server/quality-standards-administration/managing-quality-gates/introduction-to-quality-gates), [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use), and [Google SRE canary releases](https://sre.google/workbook/canarying-releases/). Apply current docs to the installed platform rather than imposing their tooling.

Maintainer examples: [evals/eval.md](evals/eval.md).
