# Norrvik: design and motion study

Reference: [Norrvik template](https://norrvik-template.modulify.website/). Inspected 2026-12-11 in the rendered browser at **1280 × 720 CSS pixels**, using screenshots, accessibility state, computed styles, scene selection, scrolling, and the global motion control. The text web reader could not access this URL; the live browser did. No template code, fonts, models, or other assets were downloaded or bundled.

## Visual direction

Norrvik resembles an architectural drawing sheet: a warm near-black canvas, ivory typography, sparse blue annotations, fine dividers, coordinate/ruler markings, numbered sections, and compact technical metadata. Large unboxed text and models carry the page. This differs from the colorful spotlight treatment on Modulify's own homepage; the two should remain separate optional directions.

The hero gives a point-cloud building most of the stage, with a short headline, supporting copy/actions, and an instrument-like bottom strip for scene controls and metrics. Later sections use oversized editorial text, a narrative column beside a persistent model region, chart panels, project rows, and map markers. Outlines and grid structure provide grouping without a repeated rounded-card shell.

## Measured snapshot

| Element | Computed value at inspected viewport |
| --- | --- |
| Body background | RGB 10, 9, 8 (`#0a0908`) |
| Heading text | RGB 236, 230, 216 (`#ece6d8`) |
| Heading family | Inter Tight / Inter Tight Fallback |
| Hero H1 | 42.24px, weight 500, line height 41.3952px, tracking -1.2672px |
| Platform heading | 32px, weight 500, line height 34.56px, tracking -0.704px |
| Evidence heading | 56.32px, weight 500, line height 56.32px, tracking -1.6896px |
| Wordmark | 15px, 3px tracking, square geometry |

These are observations, not mandatory tokens. The type hierarchy includes different section treatments rather than a uniform large H2 everywhere. Font substitution, long strings, zoom, and narrow layouts need their own checks.

## Motion mechanisms observed

| Mechanism | Observation | Transferable rule |
| --- | --- | --- |
| Scene-based hero | Four named scenes with previous/next and pause controls; selecting Living changed the model and eventually settled the headline, metrics, and scene announcement to that scene. | Define coherent scene states and test rapid navigation/interruption; do not let unrelated old metrics remain attached to a new model. |
| Point-cloud motion | Changing views, scan-like geometry, and localized blue emphasis communicate measurement and occupancy. | Animate a subject or state with meaning; do not add a canvas merely to decorate an ordinary form. |
| Editorial scroll reveal | Manifesto words brightened as scrolling progressed through the section. | Keep complete readable text available to accessibility tools and in reduced-motion/static modes. |
| Persistent model region | A model/guide region stayed beside progressing platform text; labels and model content changed with narrative progress. | Derive active step from one state/progress model and preserve ordinary scrolling and reading order. |
| Instrument controls | Technical labels, scene indicators, and motion controls form a shared frame around the visualization. | Keep controls stable, operable, and legible while the illustration moves. |

No exact easing curve, animation duration, frame rate, rendering library, or GPU budget was measured. Do not label guessed implementation details as extracted facts.

## Interaction checks and caution

Selected Scene 03 and observed its settled model/text/metrics state. Toggled the global pause control: its accessible label changed to Resume all motion, the scene control changed to Play scene, and the footer reported a paused state. Restored the original unpaused state after inspection.

While paused and scrolling to the platform, one screenshot showed guide geometry without the building; resuming showed the point cloud. This is a bounded observation, not an established root-cause diagnosis or full accessibility failure. It motivates a concrete implementation check: pause/static mode must retain a meaningful subject, not only an empty scaffold. Word highlighting also changed while scrolling in the paused mode; verify continuous playback and scroll-linked motion separately rather than assuming one toggle covers everything.

The accessibility tree exposed chart descriptions/tables and labeled scene/map controls. Their presence is useful evidence of structure, not proof that keyboard, screen-reader, touch, or chart interactions all work.

## Translation into NoSlopSkills

Use the [Norrvik-inspired profile](../skills/aman-sagar-design-rules/references/norrvik-inspired.md) for technical/editorial interfaces, architecture portfolios, scientific explainers, or a user-requested instrument-panel aesthetic. Reuse the target product's components and real data. Keep commercial/template figures labeled as demo content if used in experiments; do not repeat them as verified operational facts.

The profile contains original implementation suggestions and tuning ranges. It does not copy the template or make WebGL, oversized headings, technical labels, or scroll storytelling mandatory across all UI.

## Limits

No mobile/tablet, reduced-motion OS emulation, full keyboard traversal, screen-reader session, chart/map interaction, pointer orbit, contrast measurement, performance trace, or backend verification was performed. Navigation and contact/newsletter submission were not exercised. All site business/telemetry claims remain unverified template content. No account, subscription, deployment, commit, or push was made.
