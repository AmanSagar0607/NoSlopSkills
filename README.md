# NoSlopSkills

\<p align="center">   \<strong>Less AI slop. More actual skill.\</strong>   \<br />   A curated collection of practical AI agent skills for better work, cleaner output, and reliable execution. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Open%20Source-MIT-green?style=flat-square](https://img.shields.io/badge/Open%20Source-MIT-green?style=flat-square)" alt="MIT License" />   \<img src="[https://img.shields.io/badge/AI%20Agents-Skills-blue?style=flat-square](https://img.shields.io/badge/AI%20Agents-Skills-blue?style=flat-square)" alt="AI Agent Skills" />   \<img src="[https://img.shields.io/badge/Made%20for-Developers-black?style=flat-square](https://img.shields.io/badge/Made%20for-Developers-black?style=flat-square)" alt="Made for Developers" /> \</p>

---

## What is NoSlopSkills?

AI agents are only as useful as the instructions, workflows, and skills behind them.

**NoSlopSkills** is an open-source collection of carefully crafted agent skills designed to help AI tools produce precise, consistent, and genuinely useful results.

No bloated instructions. No generic AI-generated advice. No unnecessary complexity.

Just practical skills built for real-world execution.

## Why NoSlopSkills?

| Principle           | What it means                                  |
| ------------------- | ---------------------------------------------- |
| 🎯 **Precision**    | Clear instructions with measurable outcomes.   |
| ⚡ **Efficiency**    | Minimal context usage and unnecessary steps.   |
| 🧠 **Practicality** | Real workflows, not generic prompt templates.  |
| 🔓 **Open**         | Reusable and accessible to everyone.           |
| 🔧 **Portable**     | Tool-agnostic wherever possible.               |
| ✨ **Quality**       | Useful output over impressive-sounding output. |

## Skills

| Skill | Purpose |
| --- | --- |
| [aman-sagar-design-rules](skills/aman-sagar-design-rules/SKILL.md) | Build and audit restrained product UI, preserve existing behavior, and check accessibility and responsive layouts. Includes optional Caveman, i-have-adhd, RTK, Context Mode, code discipline, session continuity, and retrieval guidance. |

### Install and invoke

```bash
npx skills add https://github.com/AmanSagar0607/NoSlopSkills --skill aman-sagar-design-rules
```

In Codex, invoke the installed skill with:

```text
$aman-sagar-design-rules Improve this settings screen while preserving its behavior.
$aman-sagar-design-rules Audit this dashboard; report findings without editing.
```

For Claude Code, Cursor, or agents without a compatible skill loader, ask the agent to read `skills/aman-sagar-design-rules/SKILL.md` and follow its relevant references. Optional work modes are instructions, not bundled tool installations.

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

Have a skill that makes AI agents genuinely better?

Contributions are welcome.

1. Create a focused, reusable skill.
2. Keep instructions concise and actionable.
3. Include examples where they improve clarity.
4. Avoid tool-specific dependencies unless necessary.
5. Submit a pull request.

## Philosophy

> Better instructions. Better workflows. Better results.

AI should amplify actual skill, not generate more noise.

---

## License

Released under the [MIT License](LICENSE).

---

\<p align="center">
&#x20; Built with intention by \<a href="[https://amansagar.in](https://amansagar.in)">Aman Sagar\</a>.
&#x20; \<br />
&#x20; \<sub>Less noise. More signal.\</sub>
\</p>
