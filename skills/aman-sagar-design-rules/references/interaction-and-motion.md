# Interaction and motion

- Use buttons for actions and links for navigation. Give every control an accessible name; associate field labels, help, and errors programmatically.
- Implement applicable hover, focus-visible, active, disabled, pending, success, and failure states. Touch and keyboard users must not depend on hover.
- Preserve native feedback unless an accessible replacement exists. Keep focus visible and logical; never create keyboard traps.
- For dialogs and menus, use the project's accessible primitives. Check Escape, focus placement, focus return, and keyboard movement appropriate to the pattern.
- Make pending actions clear and prevent unintended duplicate submissions. Keep failures recoverable and preserve entered data where appropriate.
- Use short transitions to explain state changes. Avoid movement that destabilizes targets, delays work, or distracts from content. Framer Motion is appropriate only when the interaction warrants it and fits the stack.
- Honor reduced-motion preferences: remove nonessential movement while retaining clear state feedback.
- Keep click targets usable on touch screens and avoid tightly packed icon-only controls. Confirm names and focus states for any icon action.
