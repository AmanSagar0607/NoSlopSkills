# Frontend integrity

- Trace each action to its real handler, request, response, and recovery path. Do not claim a save, deletion, permission change, or consent persistence from a toast or screenshot.
- In React, keep user-triggered writes in the appropriate event/action path; do not introduce an Effect merely to relay a click or derive ordinary render state. Inspect current framework conventions before changing server/client boundaries. See [React's Effect guidance](https://react.dev/learn/you-might-not-need-an-effect).
- Guard duplicate user submissions while pending, restore retry after failure, and prevent older responses from overwriting a newer selection or result. For custom async components, check unmount/cancellation and state cleanup. UI guards do not prevent retries from another tab or client; server idempotency and data constraints require backend verification.
- Derive applicable partial, stale, offline, permission-denied, and optimistic-recovery states from actual contracts. Do not invent offline guarantees, progress percentages, or permission behavior to fill a design.
- Keep privileged data and authorization on the server. Avoid exposing secrets in props, logs, bundles, or errors; retain safe text rendering for untrusted strings. Consult the installed framework's official security guidance for relevant data flows. For Next.js, see [data security](https://nextjs.org/docs/app/guides/data-security).
- For destructive, consent, subscription, and data-sharing choices, make consequences and meaningful alternatives clear. Use accurate action labels and available cancellation/recovery; never promise undo if it does not exist. Verify the actual outcome and failure state.
- Preserve localization messages as complete units with the project's interpolation/pluralization support. Avoid assembling sentences by concatenation. Use logical layout properties where direction can change; test representative RTL and long-content cases when relevant.

This guide complements the project's behavior and security checks; it does not replace a server or application-security assessment.
