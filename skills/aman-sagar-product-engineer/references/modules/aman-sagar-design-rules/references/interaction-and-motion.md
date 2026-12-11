# Interaction and motion

- Use buttons for actions and links for navigation. Give every control an accessible name; associate field labels, help, and errors programmatically.
- Prefer native semantics to ARIA. Add ARIA only for missing names, relationships, or dynamic states; do not duplicate or override correct native roles. Supply useful image alternatives and hide purely decorative icons from assistive technology.
- Implement applicable hover, focus-visible, active, disabled, pending, success, and failure states. Touch and keyboard users must not depend on hover.
- Preserve native feedback unless an accessible replacement exists. Keep focus visible and logical; never create keyboard traps.
- For dialogs and menus, use the project's accessible primitives. Check Escape, focus placement, focus return, and keyboard movement appropriate to the pattern.
- Make pending actions clear and prevent unintended duplicate submissions. Keep failures recoverable and preserve entered data where appropriate.
- Make dynamic success and error feedback available to assistive technology without excessive announcements. On failed submission, move focus to an error summary or invalid field when appropriate; do not move focus for every background update. Convey status with text as well as color.
- Use short transitions to explain state changes. Avoid movement that destabilizes targets, delays work, or distracts from content. Framer Motion is appropriate only when the interaction warrants it and fits the stack.
- Honor reduced-motion preferences: remove nonessential movement while retaining clear state feedback.
- For interruptible motion, test reversal or cancellation before completion; the control must settle in a valid state. Stop listeners, timers, or frame loops introduced by the change when no longer needed. Profile reported frame drops in the actual runtime instead of inferring speed from an animation property alone.
- Keep click targets usable on touch screens and avoid tightly packed icon-only controls. Confirm names and focus states for any icon action.
