# NoSlopSkills

<p align="center">
  <strong>Less AI slop. More actual skill.</strong><br />
  A curated collection of practical AI agent skills for better work, cleaner output, and reliable execution.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Open%20Source-MIT-green?style=flat-square" alt="MIT License" />
  <img src="https://img.shields.io/badge/AI%20Agents-Skills-blue?style=flat-square" alt="AI Agent Skills" />
  <img src="https://img.shields.io/badge/Made%20for-Developers-black?style=flat-square" alt="Made for Developers" />
</p>

---

## What is NoSlopSkills?

**NoSlopSkills** provides focused instructions for building and reviewing software with AI coding agents. Each skill defines its scope, workflow, verification, and reporting. Detailed guidance loads only when needed.

This is an open-source project, and contributions are welcome: new focused skills, improvements to existing workflows, evaluation results, documentation fixes, and source/license corrections. Start with [Contributing](#contributing) or [open an issue](https://github.com/AmanSagar0607/NoSlopSkills/issues).

## Why NoSlopSkills?

| Principle | What it means |
| --- | --- |
| 🎯 **Precision** | Clear instructions with measurable outcomes. |
| ⚡ **Efficiency** | Minimal context usage and unnecessary steps. |
| 🧠 **Practicality** | Real workflows, not generic prompt templates. |
| 🔓 **Open** | Reusable and accessible to everyone. |
| 🔧 **Portable** | Tool-agnostic wherever possible. |
| ✨ **Quality** | Useful output over impressive-sounding output. |

## Skills

| Skill | Purpose |
| --- | --- |
| [aman-sagar-product-engineer](skills/aman-sagar-product-engineer/SKILL.md) | One self-contained invocation covering all seven disciplines below, with bundled guides loaded only when needed. |
| [aman-sagar-design-rules](skills/aman-sagar-design-rules/SKILL.md) | Create, improve, or audit product UI while preserving behavior. Check accessibility and rendered mobile, tablet, and desktop layouts. |
| [evidence-first-debugging](skills/evidence-first-debugging/SKILL.md) | Reproduce a software bug, trace its cause, make a focused correction, and verify the original symptom and neighboring cases. |
| [product-engineering-orchestrator](skills/product-engineering-orchestrator/SKILL.md) | Select a proportional workflow and connect requirements, implementation, and verification. |
| [product-requirements](skills/product-requirements/SKILL.md) | Turn rough ideas into evidence-backed scope, acceptance criteria, and a feasible handoff. |
| [backend-data-integrity](skills/backend-data-integrity/SKILL.md) | Preserve API contracts and data invariants across server rules, schema changes, retries, and concurrent writes. |
| [application-security-review](skills/application-security-review/SKILL.md) | Review relevant trust boundaries and security controls with evidence and focused negative tests. |
| [release-readiness](skills/release-readiness/SKILL.md) | Assess actual quality/test evidence, migrations, recovery, and operational prerequisites before release. |

### Install and invoke

For one dedicated skill containing all seven workflows, install the combined package directly from GitHub:

```bash
npx skills add https://github.com/AmanSagar0607/NoSlopSkills --skill aman-sagar-product-engineer
```

The CLI supports compatible agents including Codex, Claude Code, and Cursor. To target Codex explicitly:

```bash
npx skills add https://github.com/AmanSagar0607/NoSlopSkills --skill aman-sagar-product-engineer -a codex
```

In Codex, invoke it with `$aman-sagar-product-engineer Build this feature.` Its guides, examples, profiles, and evaluations are bundled; the seven standalone skills are optional alternatives. For other clients, use their installed-skill invocation or selection interface; exact syntax depends on the client/version.

For an agent without an Agent Skills loader, clone this repository or copy the **entire** `skills/aman-sagar-product-engineer/` folder, including its references. Then ask the agent:

```text
Read skills/aman-sagar-product-engineer/SKILL.md and follow the relevant bundled guides for this task: [your task].
```

The package provides portable Markdown instructions, not a universal runtime integration. Installation and behavior depend on the target agent; do not copy only SKILL.md and discard its supporting guides.

To install only the standalone design skill:

```bash
npx skills add https://github.com/AmanSagar0607/NoSlopSkills --skill aman-sagar-design-rules -a codex
```

To install the full published collection:

```bash
npx skills add https://github.com/AmanSagar0607/NoSlopSkills --skill '*' -a codex
```

To try changes from a local checkout:

```bash
npx skills add ./ --skill '*' -a codex
```

The Skills CLI supports project-local installation by default and global installation with `-g`; see its [installation reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) for current runtime requirements and options.

In Codex, invoke an installed skill with:

```text
$aman-sagar-product-engineer Build this feature using the relevant bundled workflows.
$aman-sagar-design-rules Improve this settings screen while preserving its behavior.
$aman-sagar-design-rules Audit this dashboard; report findings without editing.
$evidence-first-debugging Fix duplicate saves when the network response is slow.
$product-engineering-orchestrator Plan and implement tenant-scoped invoice exports.
$application-security-review Review authorization for this API; do not edit.
$release-readiness Assess this change for release; do not deploy.
```

These are Markdown Agent Skills, not runtime integrations. The Skills CLI documents Codex, Claude Code, and Cursor as installation targets; behavior in those clients has not been independently tested here. For an agent without a compatible loader, ask it to read the relevant `SKILL.md` and follow its referenced guidance.

The design skill includes optional Caveman, i-have-adhd, RTK, Context Mode, code discipline, session continuity, and retrieval guidance. These are operating instructions, not bundled tools or standalone skills.

For Modulify-like component styling, see the [rendered design study](research/modulify-design-study.md) and the skill's optional [Modulify-inspired direction](skills/aman-sagar-design-rules/references/modulify-inspired.md). This is original guidance, not a bundled Modulify template or component library.

For a technical/editorial aesthetic and scene-based animation, see the [Norrvik study](research/norrvik-design-motion-study.md) and [optional Norrvik-inspired rules](skills/aman-sagar-design-rules/references/norrvik-inspired.md), including pause, scroll, and static-fallback checks.

### Evaluation and maintenance

- [Design evaluation](skills/aman-sagar-design-rules/evals/eval.md): five core scenarios covering creation, focused polish, tables, forms, and landing pages.
- [Debugging evaluation](skills/evidence-first-debugging/evals/eval.md): reproduction, regression, and unavailable-environment cases.
- [Research and selection matrix](docs/skill-discovery.md): reviewed candidates, overlap, dependencies, and decisions.
- [Production audit](docs/production-audit.md): findings, validation evidence, and remaining limitations.
- [Phase 8 audit](docs/phase-8-audit.md): current collection checks and remaining release gates.
- [Engineering workflow](docs/engineering-workflow.md): which skill to use at each relevant SDLC stage.

### First-100 research catalogue

The [research catalogue](research/ui-skills-top-100.md) and [JSON data](research/ui-skills-top-100.json) preserve the first 100 entries in the UI Skills directory's default order. These are listed positions, not verified quality ranks. The catalogue records 96 accessible detail pages and 99 original source entrypoints, with gaps explicit. Research decisions: 0 ADOPT, 20 ADAPT, 51 REFERENCE, 29 SKIP.

The 100 researched entries are **not** 100 installed skills. The collection provides seven standalone skills and one self-contained combined package. See the [integration and attribution map](research/integration-map.md). All local instruction content is original; no upstream skill files or assets were copied. Restricted or unverified redistribution terms remain research-only.

Evaluation definitions are not proof of successful agent runs. See the audit for the checks actually performed.

For offline repository checks (Python with PyYAML available):

```bash
python scripts/validate_repository.py
```

The skills themselves require no Python runtime; the scripts are maintainer tooling.

When editing a standalone source skill, rebuild its bundled copy and check for drift:

```bash
python scripts/build_product_engineer.py
python scripts/build_product_engineer.py --check
```

Edit the maintained standalone guides, not generated files under `aman-sagar-product-engineer/references/modules/`. The builder records normalized source hashes and adapts the orchestrator to internal links.

### References and provenance

The skill uses original rules based on Aman Sagar's supplied design brief. Research references: [LeoStehlik/no-slop-ui](https://github.com/LeoStehlik/no-slop-ui) for UI guardrails and review structure, [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) for preserving meaning while removing writing filler, and its [UI Skills listing](https://www.ui-skills.com/skills/petergyang/no-ai-slop). Their skill content is not copied or bundled. The optional work modes are local interpretations of the requested topics, not claims of compatibility with third-party products.

## Design Principles

Every skill should:

- Solve a real, clearly defined problem.
- Include actionable instructions rather than vague suggestions.
- Avoid unnecessary context and token consumption.
- Work consistently across supported AI tools.
- Define expected behavior and output.
- Prefer reliable execution over elaborate explanations.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/AmanSagar0607/NoSlopSkills.git
```

Explore the skills directory and use the skills supported by your AI agent.

## Contributing

Contributors of all experience levels are welcome. Good first contributions include fixing broken references, clarifying an activation boundary, adding a realistic failure case, or reporting what happened when you used a skill on an actual task.

### Propose a change

Check [existing issues](https://github.com/AmanSagar0607/NoSlopSkills/issues) and the skill list before proposing an addition. For a substantial new workflow, open an issue describing the problem, intended user/task, overlap with existing skills, and how its benefit could be verified. Small fixes can go straight to a pull request.

### Make a contribution

1. Fork this repository, clone your fork, and create a branch for one focused change.
2. Follow the existing `skills/<skill-name>/SKILL.md` structure. Include valid `name` and `description` metadata, clear activation/exclusions, actionable instructions, practical examples, and `evals/eval.md` with observable success and failure criteria.
3. Keep the entrypoint concise. Put conditional detail in linked references; reuse existing guidance and avoid overlapping skills, unnecessary dependencies, and unrelated refactors.
4. For research, retain source URLs, attribution, inspection limits, and the original ordering when relevant. Verify redistribution terms before including third-party content. Do not assume a repository license covers linked assets.
5. Run the offline validator and review the diff:

   ```bash
   python scripts/validate_repository.py
   git diff --check
   ```

   Maintainer tooling requires Python and PyYAML (`python -m pip install PyYAML` if it is not already available). The skills themselves do not depend on Python.

6. Run the relevant evaluation scenarios when possible. Record the agent/version, task, observed result, and remaining gaps. A validation pass is not a behavioral benchmark; mark checks you could not run as unverified.
7. Update the skill table and usage instructions if adding or renaming a skill, then [open a pull request](https://github.com/AmanSagar0607/NoSlopSkills/pulls).

### What to include in your pull request

- The concrete problem and what changes for the user.
- The files/skills affected and why the change belongs in this collection.
- Checks actually performed, useful before/after evidence, and unverified behavior.
- Attribution and license details for any third-party material.

Use synthetic or redacted examples. Do not include credentials, private logs, customer records, or assets you cannot redistribute. Original contributions are submitted under this repository's MIT license; third-party material must retain its applicable terms and notices.

## Philosophy

> Better instructions. Better workflows. Better results.

AI should amplify actual skill, not generate more noise.

---

## License

Released under the [MIT License](LICENSE).

---

<p align="center">
  Built with intention by <a href="https://amansagar.in">Aman Sagar</a>.<br />
  <sub>Less noise. More signal.</sub>
</p>
