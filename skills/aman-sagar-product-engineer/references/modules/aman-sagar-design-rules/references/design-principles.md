# Design principles

Use modern, refined product design: content hierarchy, alignment, and consistency should make the next action obvious. Linear, Vercel, Raycast, Stripe, and developer tools are references for clarity, not templates to imitate or brands to import.

- Identify the screen's job before choosing its composition. A settings screen needs understandable groups and save feedback; an operations screen needs readable records and actionable status.
- Preserve the project's visual identity and working behavior. Inspect nearby screens before proposing a new pattern.
- Prefer existing stack and conventions. React/Next.js, TypeScript, Tailwind, shadcn/ui, Geist, Lucide, and Framer Motion are options when appropriate, never a required bundle. Other frameworks and plain HTML are equally valid.
- Reuse accessible components before building equivalents. Add a component only when existing primitives cannot express the needed behavior clearly.
- Tie color, emphasis, and decoration to meaning. Explain an unusual visual treatment by its product purpose, rather than by trend popularity.
- Use real data contracts. If data is unavailable, show an honest empty or unavailable state. Demo fixtures must be explicitly labeled and confined to demo contexts.
- Preserve localization, validation, permissions, routing, analytics, and loading/error behavior touched by the change. Do not hide a functional defect behind a visual improvement.
