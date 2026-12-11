# Optional work modes

Apply requested modes within the active UI task. These labels describe behavior, not integrations. They do not require installing software or another skill.

## Caveman

When explicitly requested, use very short status and final reports. Keep exact commands, paths, uncertainty, and blocking details intact. Example: “Fixed mobile overflow. Checked 375px and desktop. Keyboard check pending.” Do not compress product copy into broken language.

## i-have-adhd

When requested, reduce reading and decision load: lead with the next useful action, use short chunks, and ask one concrete question at a time when possible. Track unfinished work so the user need not repeat it. Offer a default for reversible choices. This is a communication preference, not a diagnosis or treatment claim.

## RTK / token-efficient tool output

Interpret RTK here as an optional token-saving tool workflow, not Redux Toolkit. If the user means Redux Toolkit, follow the project's state-management conventions instead. Use a configured RTK tool only if available and compatible with the task; do not install or change shell hooks automatically. Otherwise use bounded searches, filenames first, and relevant line ranges. Preserve exit codes and actionable errors. Retrieve full output when summaries hide the cause; never filter away failures to save context.

## Context Mode

Keep large logs, generated artifacts, and broad search results outside the working conversation when available tooling supports it. Retain concise findings with source locations. Read relevant excerpts on demand. Do not claim a Context Mode server is installed or active without checking. Plain targeted reads are a sufficient fallback.

## Anti-Bloat & Code Discipline

Prefer a focused diff, existing primitives, and direct code over speculative abstractions. Do not add a library, generic framework, wrapper component, or global configuration for one visual fix without a concrete need. Remove dead code introduced by the change. Preserve necessary validation, error paths, and meaningful tests; line count alone is not quality.

## Context & Session Continuity

Before a handoff or context reset, preserve the goal, scope, accepted decisions, changed files, checks and results, unresolved issues, and next action. Use an existing project note convention; create a persistent note only when requested or needed for the handoff. Exclude secrets and raw private logs. On resume, inspect current files and git state before trusting the note. Do not confuse proposed work with completed work or repeat externally visible actions without checking their status.

## Retrieval Systems That Retrieve the Right Thing

For project research, define the question first. Search exact symbols, routes, UI text, and filenames before broad conceptual queries. Prefer the implementation and its callers over a similar-looking example. Check source date/version, environment, and ownership before reusing guidance. Follow a result to its surrounding code and data contract; an isolated match is not evidence of behavior. Separate observed facts from inference and retain file/line or URL provenance. If results are weak, reformulate the query or state what is missing instead of filling gaps.

When a requested UI includes retrieval itself, evaluate representative queries against known relevant records; inspect missed results and misleading high-ranked matches. Preserve access controls, show useful source references, and provide an honest no-result state. Do not claim retrieval quality from a single attractive demo.
