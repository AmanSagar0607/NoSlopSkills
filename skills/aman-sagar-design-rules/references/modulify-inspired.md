# Optional Modulify-inspired direction

Use when the user requests Modulify-like components or an expressive dark product presentation. Reference: [homepage](https://modulify.ai/) and [gallery](https://modulify.ai/templates). Translate hierarchy and component relationships into original work. Preserve an existing identity unless the requested scope includes changing it.

## Visual contract

- Use a dark canvas, slightly lifted surfaces, readable light text, and restrained separators. Define roles through project tokens; check muted text and focus contrast instead of copying a low-opacity treatment by eye.
- Reserve orange/purple/magenta lighting or a gradient perimeter for a primary presentation region or explicitly emphasized component. Keep a solid readable interior. Dense tables, form fields, and navigation usually need quieter surfaces.
- Give marketing headings generous scale and deliberate wrapping; keep product labels compact and task-focused. Use the project's font first. Similar hierarchy does not require Modulify's fonts.
- Use larger radii for broad showcase panels and smaller consistent radii for controls. Let content and available space determine padding; avoid equal oversized cards for every item.
- Make product imagery or real working content the focal point of preview/feature cards. Use varied grid spans when the information justifies them; stack in a meaningful order on narrow screens.

## Component recipes

| Pattern | Build contract |
| --- | --- |
| Primary action | Light solid button on dark surface, clear verb/object, strong focus, applicable pending and disabled states. |
| Composer | Labeled multiline input, spacious interior, one primary action, useful suggestion shortcuts, recoverable submission errors. Optional perimeter lighting stays decorative. |
| Feature card | Owned/licensed product preview, short heading, one useful explanation; shared padding and alignment across variants. |
| Preview gallery | Consistent media ratio and metadata placement, separate preview/select actions, search/filter state, empty and unavailable-image cases. |
| Category shortcut | Quiet control with a clear selected state if selectable; wrap naturally and remain operable by keyboard and touch. |

Motion should communicate state. Keep readable content available without scroll animations and provide a reduced-motion alternative for moving lighting or automatic showcases. Avoid pointer-only preview actions.

Before reporting completion, inspect the rendered hierarchy and contrast, actual actions, narrow layouts, long content, keyboard focus, and motion behavior. These are implementation requirements, not claims that Modulify itself passed an accessibility or performance audit. Use original copy, media, geometry, and brand details; do not reproduce their whole page as a component template.
