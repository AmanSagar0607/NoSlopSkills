# Layout and typography

- Inspect existing tokens first. If no spacing system exists, a small scale such as 4, 8, 12, 16, 24, and 32px is a starting point; choose by grouping and density rather than enforcing arbitrary values.
- Make related controls visibly closer than separate sections. Align headings, field labels, table columns, and actions to shared edges.
- Keep navigation, sidebar, header, and content geometry consistent with neighboring screens. Avoid extra shells that reduce useful space.
- Design narrow layouts deliberately: wrap or stack actions, give navigation a usable compact form, and preserve reading order. For wide tables, use intentional horizontal scrolling or a task-appropriate alternate view rather than clipped columns.
- Check long labels, translated text, large values, empty records, and zoom. Use flexible sizing; avoid fixed heights that truncate content.
- For numeric columns, preserve readable alignment and meaningful units; use tabular numerals when supported and appropriate. Check font fallback/actual loaded weights and mixed-script strings before changing typography to fit idealized samples.
- Keep the current font unless there is a product reason to change it. Geist is an option for a new system, not a mandatory download.
- Establish a small type hierarchy with consistent weight, line height, and tracking. Keep body and supporting text readable at the intended density; do not shrink essential content to fit a mockup.
- Use uppercase sparingly. Retain real heading semantics even when visual sizes differ. Let readable line lengths and content determine width.
- Use coherent surface, border, text, and status tokens. Verify contrast for normal, muted, error, and focus states in supported themes.
