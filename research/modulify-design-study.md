# Modulify design study

Source: [Modulify homepage](https://modulify.ai/) and [template gallery](https://modulify.ai/templates). Inspected 2026-12-11 through rendered browser views and read-only computed-style inspection. This is an inspiration study, not a source-code extraction or a license to redistribute their templates.

## Direction observed

The homepage combines a dark, restrained product surface with a brighter acquisition area. A centered headline, short explanation, large prompt field, and clear primary action establish the hierarchy. Orange, purple, and magenta lighting concentrates around the hero/composer rather than every control. Large section gaps separate the showcase from a feature grid with real interface imagery.

The template gallery uses a quieter version of that language: centered introductory type, small metadata pills, a broad search field with a category control, preview-led cards, concise titles, and category labels. Different previews retain their own identities; the surrounding gallery supplies consistency.

## Measured versus inferred

At the inspected **1000 × 893 CSS-pixel viewport**, computed styles reported:

| Element | Observed value |
| --- | --- |
| Homepage H1 | 48px, weight 500, 62.4px line height, -0.48px tracking |
| Section H2 | 48px, weight 500, 57.6px line height |
| Feature H3 | 16.8px, weight 500, 25.2px line height |
| Heading font stack | Neutralsans Medium / Neutralsans / Arial / sans-serif |
| Prompt textarea | IBM Plex Sans, 17px, 25.5px line height |
| Suggestion buttons | IBM Plex Sans, 14px, 20px line height, 8px radius |
| Heading text color | RGB 245, 245, 245 |

These values are one rendered snapshot, not a complete token system or responsive specification. Dark layered surfaces, soft perimeter lighting, generous radii on large presentation panels, and media-heavy card hierarchy were visually observed. Proposed implementation values should be chosen for the target product rather than presented as measured Modulify tokens.

## Component patterns to translate

| Component | Useful mechanism | Adaptation for our work |
| --- | --- | --- |
| Prompt composer | Large input surface with an obvious action | Real label and pending/error states; optional branded perimeter effect. |
| Primary button | Strong light-on-dark surface contrast | One clear action; consistent size and keyboard focus. |
| Suggestion row | Small, quiet shortcuts below the main input | Useful examples that populate real input; wrap without hiding actions. |
| Feature grid | Unequal card widths and large product previews | Let content importance determine span; maintain a shared text baseline and spacing system. |
| Preview card | Image first, concise metadata beneath | Stable aspect ratio, honest thumbnail, visible preview action, robust missing-image state. |
| Gallery toolbar | Wide search paired with a category selector | Real filtering, keyboard operation, result counts, and empty state. |
| Section heading | Large headline with constrained supporting text | Keep expressive typography on presentation surfaces; use smaller hierarchy in working tools. |

## Application to Aman Sagar's preferences

This reference supports purposeful gradients, glow, rounded presentation panels, and cards. Existing rules should evaluate whether those treatments clarify hierarchy and identity, rather than reject them automatically. Apply the [optional Modulify-inspired profile](../skills/aman-sagar-design-rules/references/modulify-inspired.md) when requested. It does not change the default identity of an existing app.

Do not copy Modulify's logo, exact marketing text, screenshots, proprietary fonts, or template designs into the collection. No such assets or code were downloaded or bundled. Use original content and project-owned or appropriately licensed media/fonts.

## Inspection limits

Rendered homepage hero, showcase, feature cards, and gallery were inspected at the browser's existing viewport. The gallery's search/category and preview controls were observed, but their behavior was not exercised. No account was created, prompt submitted, template cloned, or paid feature used. Mobile layouts, keyboard accessibility, contrast ratios, reduced-motion behavior, generation quality, and backend/security claims were not verified. Scroll-triggered visibility and changing prompt text were observed; animation timing and frame performance were not measured.
