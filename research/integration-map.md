# Integration map and attribution

These are original NoSlopSkills instructions informed by research, not redistributed upstream skills. All original content retains the root [MIT license](../LICENSE). ADAPT refers to selecting concepts and independently expressing them for this collection. No upstream code, prose instructions, examples, screenshots, assets, or tools were vendored.

| Directory positions / sources | Concept retained | Local destination |
| --- | --- | --- |
| 1 accessibility; 88 better-accessibility | Evidence-based accessibility and semantics | [Interaction guidance](../skills/aman-sagar-design-rules/references/interaction-and-motion.md), [QA](../skills/aman-sagar-design-rules/references/review-checklist.md) |
| 5 accessible-animation; 18 animate; 28 animation-performance | Reduced motion, valid interrupted states, measured runtime performance | [Interaction guidance](../skills/aman-sagar-design-rules/references/interaction-and-motion.md) |
| 6 adapt; 14 alignment; 51 audit; 70 balise-content-test | Viewport/input honesty, geometry evidence, difficult realistic content | [QA](../skills/aman-sagar-design-rules/references/review-checklist.md) |
| 35 api-and-interface-design | Caller-aware contracts and compatibility | [Backend/data integrity](../skills/backend-data-integrity/SKILL.md) |
| 48 ask-matt | Proportional routing and context boundaries | [Orchestrator](../skills/product-engineering-orchestrator/SKILL.md) |
| 53 audit-ai-design-slop | Focused evidence-led cleanup within identity | [Anti-slop guide](../skills/aman-sagar-design-rules/references/anti-ui-slop.md) and existing audit workflow |
| 57 audit-verify-explain-grade-5 | Distinguish observations, checks, and conclusions | [Release readiness](../skills/release-readiness/SKILL.md) |
| 72 balise-handoff | Scope, source of truth, open decisions, testable handoff | [Requirements](../skills/product-requirements/SKILL.md) |
| 75 balise-trustworthy-flows; 76 balise-ui-states; 91 better-layout; 95 better-writing | Honest consequential choices, recovery states, logical layout, localized messages | [Frontend integrity](../skills/aman-sagar-design-rules/references/frontend-integrity.md) |
| 87 best-practices | Evidence rather than scanner-only security conclusions | [Security review](../skills/application-security-review/SKILL.md), grounded in official OWASP guidance |
| 93 better-typography | Real fonts and difficult data typography | [Layout/typography](../skills/aman-sagar-design-rules/references/layout-and-typography.md) |

Every source URL, author, exact position, classification, and license observation is in the [catalogue](ui-skills-top-100.md) and [machine-readable data](ui-skills-top-100.json). Existing evidence-first-debugging originated in the earlier research pass, not a substituted member of this first-100 snapshot; this pass adds a focused duplicate-write investigation check.

## Original engineering additions

Requirements, backend/schema, security, release operations, and orchestration are original compositions supporting the supplied Phase 8 brief. The top-100 list alone does not cover every engineering discipline. Official research supplements it rather than falsely relabeling additional references as top-100 entries:

- [GOV.UK user needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs) informs evidence-driven requirements.
- PostgreSQL [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) and [isolation](https://www.postgresql.org/docs/current/transaction-iso.html) inform relational invariants; use the installed engine/version.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), and [REST security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) inform scoped security checks.
- [React Effects](https://react.dev/learn/you-might-not-need-an-effect) and [Next.js data security](https://nextjs.org/docs/app/guides/data-security) inform frontend state/data boundaries, not a required stack.
- [WAI tutorials](https://www.w3.org/WAI/tutorials/), [shadcn/ui](https://ui.shadcn.com/docs), [MDN performance](https://developer.mozilla.org/en-US/docs/Web/Performance), and [Vercel guidelines](https://vercel.com/design/guidelines) were consulted as interface references; no wholesale style/system migration is prescribed.
- [SonarQube gates](https://docs.sonarsource.com/sonarqube-server/quality-standards-administration/managing-quality-gates/introduction-to-quality-gates), [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use), and [SRE canaries](https://sre.google/workbook/canarying-releases/) inform release evidence and recovery planning. No SonarQube analysis or deployment is claimed here.

## Redistribution boundaries

No ADOPT candidates were selected. ADAPT candidates had MIT or Apache-2.0 license text observed, but the local work does not copy their protected expression. For any future direct import, preserve the exact applicable license, copyright, NOTICE files, modifications notices, and asset-specific terms; do not place everything under MIT by assumption.

No ancestor license file was verified for AccessLint accessibility-diff/scan, anti-ai-slop-writing, or edenspiekermann's apply/audit-design-system entries. The current exact-name audit-and-fix source is absent. These remain research-only. blueprint-animation explicitly uses CC BY-NC 4.0 and cannot be bundled as unrestricted MIT content. A repository license does not automatically grant rights to linked photographs, fonts, logos, reference designs, or datasets.
