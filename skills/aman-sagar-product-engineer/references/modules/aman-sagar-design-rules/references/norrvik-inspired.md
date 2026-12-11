# Optional Norrvik-inspired UI and motion

Activate when the user requests [Norrvik-like](https://norrvik-template.modulify.website/) architectural, technical/editorial, or instrument-panel styling. Use original content and visuals; preserve existing behavior and scope. This direction is separate from Modulify's colorful marketing treatment.

## Layout and components

- Start with a warm dark canvas, ivory text, thin structural borders, and one sparse signal accent. Treat rulers, coordinates, figure IDs, and small technical labels as contextual metadata; omit invented precision and fake live status.
- Pair expressive editorial headings with compact supporting labels and readable body copy. Keep the current font unless a change is requested or justified. Tight heading spacing must survive wrapping, zoom, fallback fonts, and localization.
- Prefer aligned sections, project rows, definition lists, tables, and square outlined actions over a card around every element. Use a common grid and consistent gutters; let content determine density.
- A large visualization should explain the product or subject. Place stable controls and a concise text alternative beside it; provide useful static content if animation or graphics are unavailable.

## Motion contract

1. Model each scene as one coherent state: subject, title, description, metrics, link target, selection indicator, and accessible status. Coordinate transitions and interruption; rapid selection must settle on the latest request without mismatched data.
2. Keep camera drift, scan sweeps, point transitions, and data emphasis purposeful and secondary to reading. Offer clear scene navigation and pause/play controls. Avoid autoplay announcements that continually interrupt assistive technology.
3. For scroll narratives, use one explicit progress/active-step model. Preserve document reading order, keyboard access, touch scrolling, and a direct path past long pinned regions. Avoid trapping readers in an animation sequence.
4. Under reduced motion, stop nonessential orbit, morphing, parallax, and animated text progression. Show a complete readable/static state with all information and actions available. A pause control must retain the subject, not leave only scaffolding or blank space; define its scope honestly.
5. Bound rendering cost to the actual device/runtime. Stop offscreen or hidden-tab loops, cap rendering resolution/geometry when necessary, and clean up listeners/resources. Use an existing renderer only when it is needed; no WebGL dependency for ordinary controls.

Original tuning suggestions, **not measured Norrvik timings**: start with 120–180ms for control feedback, 300–500ms for a local reveal, and 600–1000ms for a substantial scene change. Adjust to distance, interruption, task frequency, and measured performance. Keep small staggers short and bounded; never delay access to content or actions until a decorative sequence finishes.

## Verify

Check normal/static/reduced-motion states, rapid next/previous selection, pause/resume midway, scrolling in both directions, keyboard focus, narrow-layout reading order, and missing/failed graphics. Verify chart data has a non-visual route. Profile actual frame problems before claiming smoothness or reduced GPU cost. Use real target-product data; template screenshots and statistics are not operational evidence.
