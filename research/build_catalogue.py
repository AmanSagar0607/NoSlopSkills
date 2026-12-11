"""Render the catalogue using explicit editorial decisions and fetched evidence.

No network calls or skill execution. Run after inspect_sources.py.
"""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]

TARGETS = {
    1: "skills/aman-sagar-design-rules/references/review-checklist.md",
    5: "skills/aman-sagar-design-rules/references/interaction-and-motion.md",
    6: "skills/aman-sagar-design-rules/references/review-checklist.md",
    14: "skills/aman-sagar-design-rules/references/review-checklist.md",
    18: "skills/aman-sagar-design-rules/references/interaction-and-motion.md",
    28: "skills/aman-sagar-design-rules/references/interaction-and-motion.md",
    35: "skills/backend-data-integrity/SKILL.md",
    48: "skills/product-engineering-orchestrator/SKILL.md",
    51: "skills/aman-sagar-design-rules/references/review-checklist.md",
    53: "skills/aman-sagar-design-rules/references/anti-ui-slop.md",
    57: "skills/release-readiness/SKILL.md",
    70: "skills/aman-sagar-design-rules/references/review-checklist.md",
    72: "skills/product-requirements/SKILL.md",
    75: "skills/aman-sagar-design-rules/references/frontend-integrity.md",
    76: "skills/aman-sagar-design-rules/references/frontend-integrity.md",
    87: "skills/application-security-review/SKILL.md",
    88: "skills/aman-sagar-design-rules/references/interaction-and-motion.md",
    91: "skills/aman-sagar-design-rules/references/frontend-integrity.md",
    93: "skills/aman-sagar-design-rules/references/layout-and-typography.md",
    95: "skills/aman-sagar-design-rules/references/frontend-integrity.md",
}

# Position | decision | concrete review judgment | runtime/authoring context
# These are editorial assessments, not scores or claims of successful execution.
REVIEWS = """
1|ADAPT|Rendered-node evidence and manual checks strengthen our existing accessibility review; keep conformance claims bounded.|Browser and optional audit tools
2|REFERENCE|Compact entrypoint routes substantial accessibility patterns to references; overlaps our design skill rather than earning a duplicate.|Web and assistive-technology testing
3|REFERENCE|Baseline comparison is useful for regression detection, but absent license evidence prevents vendoring and the workflow depends on AccessLint.|AccessLint engine and live page
4|REFERENCE|Selector-grounded scan output is useful evidence, not proof of complete accessibility; no license file located.|AccessLint engine and live page
5|ADAPT|Tiered reduced motion preserves meaningful state feedback rather than disabling everything; add lifecycle verification to motion guidance.|CSS or optional animation libraries
6|ADAPT|Context-aware layout adaptation improves tablet and input-mode coverage; reject fixed navigation recipes as universal defaults.|Web; separate native routing upstream
7|SKIP|A precise Three.js orbit technique is useful only for that requested effect; not a default product-engineering capability.|Three.js and frame loop
8|SKIP|A specific WebGPU cursor effect adds a specialized visual dependency outside our product baseline.|Shaders WebGPU and canvas
9|SKIP|An agency art-direction recipe would impose an unrelated identity on ordinary product screens.|Web layout with prescribed style
10|REFERENCE|A version-matched browser workflow is valuable external tooling; do not repackage an executable discovery stub as an original skill.|agent-browser executable and browser
11|REFERENCE|The entrypoint delegates to a package-installed PR visualization guide; it is not a self-contained general review workflow.|PR Lens package and CLI
12|REFERENCE|Trust and memory concepts are relevant to agent products, but a broad relationship model should not impose persistent memory on all applications.|Agent-product design and memory architecture
13|SKIP|A locked glowing component recipe is narrow visual production work, not a reusable engineering workflow.|React and animated CSS
14|ADAPT|Live measurements distinguish alignment defects from taste; keep geometry evidence proportional to the changed surface.|Live browser measurements
15|SKIP|Particle simulation and decorative ambience are feature-specific effects; do not add them to ordinary UI tasks.|Canvas or DOM animation
16|REFERENCE|Interactive explanatory SVG has genuine documentation value, but the large entrypoint and rendering scope belong in a separate specialist tool.|SVG with optional WebGL
17|REFERENCE|Illustration assets are a separate deliverable from product UI and require their own rendering and originality checks.|SVG asset generation
18|ADAPT|Purpose and interruption should precede animation-library choice; incorporate a narrow cancellation check without adopting the whole motion workflow.|Web animation runtime
19|REFERENCE|Purposeful motion overlaps the selected motion sources; retain as an alternative reference rather than duplicate rules.|Web animation; runtime-specific choices
20|REFERENCE|State-transition reasoning is useful, but its motion role is already covered by the selected adaptation.|Web motion and live inspection
21|SKIP|Construction reveals depend on a specific 3D asset workflow and are unrelated to our general product baseline.|Three.js assets
22|REFERENCE|Expo animation guidance is useful for an explicit native task, but does not justify mandatory Reanimated dependencies in a web collection.|Expo, Reanimated, Gesture Handler
23|SKIP|Ink-landscape animation is a narrow art treatment; retain source attribution only.|Drawing assets and scroll animation
24|SKIP|A procedural bird rig is a specialized 3D feature rather than general frontend engineering.|Three.js geometry and rigging
25|REFERENCE|Concrete overlay patterns and state transitions are useful, but copying library-specific conventions would constrain existing component systems.|Prototyper UI conventions
26|SKIP|Sprite-sheet production and pet assets are outside this collection's product-engineering scope.|Raster/sprite authoring and target renderer
27|REFERENCE|Intersection-based motion offers a focused reference for requested scroll effects; avoid adding scroll motion by default.|IntersectionObserver and CSS
28|ADAPT|Rendering-pipeline diagnosis supports measured animation performance checks; avoid promising performance from property choice alone.|Browser profiling and animation runtime
29|REFERENCE|Coherent choreography is useful context; named-company aesthetics should remain inspiration rather than a universal motion system.|Web motion system
30|REFERENCE|A motion vocabulary can clarify a specific brief, but a long glossary should not load during every frontend task.|Motion design language
31|REFERENCE|Explicit TypeScript conventions can help a matching project; importing personal tool defaults would override existing repository conventions.|JavaScript/TypeScript and Vitest preferences
32|SKIP|UnoCSS and author-specific design defaults are too prescriptive for our framework-neutral design skill.|UnoCSS and antfu tooling
33|REFERENCE|Concrete writing checks can aid editing, but universal banned vocabulary and unverified redistribution terms rule out import.|Prose editing; no license file located
34|REFERENCE|A small voice-preserving editor is a useful external option; general writing remains outside design activation.|Prose editing
35|ADAPT|Contract-first design and compatibility checks fill a real API gap; build original backend guidance rather than importing a long general interface manual.|API and module contracts
36|REFERENCE|Platform-aware HIG routing is useful on Apple-specific projects; broad reference loading and platform assumptions do not belong in default web polish.|Apple HIG and optional design tools
37|REFERENCE|Direct manipulation and interruption are useful specialist references; spring-based Apple behavior is not universally appropriate.|Gesture and animation runtime
38|REFERENCE|A tiered HIG reference loader is valuable when native Apple work is explicitly requested; it overlaps other platform references.|Apple-platform design documents
39|REFERENCE|Installed web-app behavior needs real Safari/device verification; retain as an explicit platform reference rather than imply simulator coverage here.|Safari installed web apps
40|REFERENCE|Native fidelity and live verification are useful, but the bundled mobile defaults and research workflow are more specific than our collection.|Expo/React Native and optional research tools
41|SKIP|This is a service-specific MCP usage skill; the project does not require or install Appllama.|Appllama MCP
42|REFERENCE|Reconnect-to-system reasoning is useful, but Figma mutation requires specific tools and no redistribution license was found.|Figma and published components
43|REFERENCE|Validated architecture diagrams can help explain systems, but authoring/export machinery is a separate specialist capability.|HTML/SVG and optional rendering/export tools
44|SKIP|Archify maintenance triage applies to that upstream project, not general product code review.|Archify repository context
45|REFERENCE|Evidence-led extraction and independent packaging are useful maintainer ideas, but demos/gallery/commit instructions would broaden ordinary skill work.|Skill authoring and demo tooling
46|SKIP|ASCII rendering is a specialized visual technique, not a missing general engineering capability.|Canvas, terminal, or Three.js
47|SKIP|An ASCII miniature scene imposes a particular art style and 3D dependency.|Three.js and glyph rendering
48|ADAPT|Task routing and context boundaries inform a small orchestrator; do not import an entire companion-skill suite.|Upstream engineering skill suite
49|REFERENCE|Troubleshooting toast state is useful when Sonner already exists; installing it by default would violate stack preservation.|React and Sonner
50|SKIP|Atmospheric glow backgrounds are a style recipe, not a reusable product workflow.|CSS/compositing effects
51|ADAPT|A scoped report separating evidence and impact strengthens QA; use the current reference module rather than an obsolete entrypoint layout.|UI audit with optional browser
52|REFERENCE|A ranked interface audit overlaps selected review guidance and relies on a companion collection; directory detail page was unavailable.|Browser and companion interface skills
53|ADAPT|Removal-first, evidence-backed findings support focused cleanup without speculative redesign.|Screenshots, source, or browser evidence
54|REFERENCE|The directory description suggests fixes while its mirrored instructions specify assessment-only; current exact-name source is absent, so do not integrate.|AccessLint companion workflows
55|REFERENCE|Component/token drift auditing is useful for Figma work, but no license file was found and this does not replace code-system inspection.|Figma design system
56|REFERENCE|Source provenance and originality review can prevent inappropriate copying; keep legal conclusions outside a UI implementation checklist.|Reference assets and source registry
57|ADAPT|Separate observations, executed checks, and plain-language conclusions; use this reporting discipline in release review.|Existing project verification tools
58|SKIP|An asset-search workflow does not verify image redistribution rights; directory or repository license does not cover third-party photos.|Aura Assets and image licensing
59|SKIP|Game traversal and level geometry are outside our ordinary product-engineering scope.|Three.js game runtime
60|SKIP|A particular animated avatar character is an art deliverable, not core product engineering.|SVG/DOM character animation
61|REFERENCE|Evidence-backed token extraction is useful when specifically requested; avoid adding an Awwwards MCP dependency to every design task.|Awwwards MCP and captures
62|REFERENCE|Reference discovery has value, but MCP setup and large inspiration loops add unnecessary overhead to small changes.|Awwwards MCP and live references
63|REFERENCE|Frame-by-frame comparison helps reference-matching tasks; this specialized capture workflow is not a default polish requirement.|Awwwards MCP and video captures
64|REFERENCE|Section-level gates are useful for large reference builds but can obstruct ordinary focused modifications.|Reference capture and browser verification
65|SKIP|A WebGL grid background is a narrow visual effect and adds rendering cost without a general product need.|WebGL
66|SKIP|Pointer badge trails are specialist decoration; source recovered but directory detail unavailable.|DOM pointer animation
67|REFERENCE|Affinity document literacy is useful for that native app, not a missing web engineering workflow; source recovered despite page failure.|Affinity documents
68|SKIP|Native Affinity automation requires its own MCP and document model; no such integration is being bundled.|Affinity MCP
69|REFERENCE|Brand naming is distinct product strategy; use as a source on explicit branding work, not a default engineering stage.|Brand research; partly French instructions
70|ADAPT|Adversarial content cases improve UI QA; adapt to code as well as Figma without introducing a design-tool requirement.|Figma upstream; platform-neutral test idea
71|REFERENCE|Design-to-code token modeling is useful, but existing component-system reuse already covers the ordinary case.|Figma-to-code workflow
72|ADAPT|Explicit source of truth, open decisions, and acceptance evidence inform requirements handoff and continuity.|Figma upstream; original text handoff locally
73|REFERENCE|An exportable idea trace can support discovery, but canvas-specific workflow is unnecessary for the lean requirements skill.|IDEA/canvas workflow
74|SKIP|Rendered motion-graphic production is a separate media pipeline, not product interface implementation.|Motion graphics and rendering
75|ADAPT|Consequential choices need clear consequences and reversible recovery where possible; add focused consent/destructive-action review.|Figma upstream; web flow adaptation
76|ADAPT|Offline, permission-denied, and recovery states close gaps beyond generic loading/error checks.|Figma upstream; code-state adaptation
77|REFERENCE|Terminology and meaning preservation are useful, but selected writing guidance already covers this UI scope.|Figma, code, screenshots, or localization files
78|REFERENCE|A curated reference catalogue supports design research, but should not impose extensive browsing on every task.|Design references and optional connected sources
79|REFERENCE|Motion research and small prototypes are useful for explicit motion work; companion catalogs are not required locally.|Browser/design tooling
80|SKIP|Banner production depends on multiple companion skills and image workflows; not a distinct core engineering gap.|Image tools and companion design skills
81|REFERENCE|A concise cleanup checklist is useful, but stack assumptions and aesthetic defaults overlap existing Aman rules.|Web frontend and preferred component tooling
82|SKIP|A border-beam package is appropriate only for a requested effect, not mandatory state feedback.|React and border-beam
83|REFERENCE|Shadow recipes can inform a specific elevation decision; fixed values should not override project tokens.|CSS shadows
84|SKIP|Always asking before design decisions creates unnecessary approval friction and conflicts with authorized focused implementation.|Design workflow with mandatory questions
85|REFERENCE|Exploring art direction can improve a new brand surface, but forced extremes and a large prompt are unsuitable for routine polish.|Frontend design with exploration
86|SKIP|A fixed multi-candidate studio process is too large and prescriptive for the collection's proportional workflow.|Frontend design with multiple candidates
87|ADAPT|Evidence-led browser quality checks inform release verification; broaden security from official OWASP guidance rather than treating a browser scan as sufficient.|Browser audits and project tooling
88|ADAPT|Correct semantics and distinguishable focus inform concrete UI checks; avoid copying a full companion accessibility skill.|Web keyboard and assistive technology
89|REFERENCE|Semantic color roles and gamut awareness are useful, but converting every project to OKLCH would be an unrequested migration.|CSS color and optional Tailwind
90|REFERENCE|Evidence-oriented review and scope resolution are useful but overlap the selected audit sources and require companion rules upstream.|Interface skill suite
91|ADAPT|Logical properties and reading-order checks strengthen internationalized responsive layouts.|Web layout and responsive inspection
92|REFERENCE|Exact motion values are useful within an established system; project-specific timing should not become universal rules.|CSS and animation libraries
93|ADAPT|Font loading, wrapping, and data typography merit focused QA without forcing a new typeface.|Web typography
94|REFERENCE|Optical alignment and surface detail can improve polish; exact radius formulas remain optional project choices.|CSS surface and component styling
95|ADAPT|Inventory existing strings and preserve whole localized messages; integrate concise copy checks rather than duplicate an editor.|UI strings and localization
96|REFERENCE|Brief expansion is useful for commissioned motion work; fixed reference counts and capture loops are excessive for small product tasks.|Reference media and prompt tooling
97|SKIP|A blue-cloud visual system is a specific art direction rather than a universal product-design standard.|Prescribed CSS design system
98|SKIP|A dark-glass visual system would replace existing identity without demonstrated need.|Prescribed CSS/glass design system
99|REFERENCE|Blueprint explainers can communicate architecture, but non-commercial licensing prevents bundling into the unrestricted MIT collection.|Figma and animation starter; CC BY-NC 4.0
100|SKIP|A WebGL bloom-text recipe is specialist decoration with no distinct general engineering role.|WebGL shaders and typography effect
""".strip()


def build():
    path = ROOT / "research/ui-skills-top-100.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    fallback = json.loads((ROOT / "research/directory-unavailable.json").read_text(encoding="utf-8"))
    for patch in fallback:
        data["entries"][patch["position"] - 1].update({k: v for k, v in patch.items() if v is not None})
    reviews = {int(row.split("|", 3)[0]): row.split("|", 3)[1:] for row in REVIEWS.splitlines()}
    assert set(reviews) == set(range(1, 101))
    for entry in data["entries"]:
        decision, judgment, context = reviews[entry["position"]]
        ins = entry["inspection"]
        entry["directory_headings"] = entry.get("directory_headings", [])[:5]
        words = ins.get("source_word_count")
        licenses = sorted({l["detected_license"] for l in ins.get("licenses", []) if l["accessed"]})
        license_note = "; ".join(licenses) if licenses else "No verified ancestor license file; redistribution not approved"
        if entry["position"] == 99:
            license_note = "CC BY-NC 4.0; commercial use requires author permission; no content imported"
        entry["evaluation"] = {
            "decision": decision,
            "practical_usefulness": judgment,
            "instruction_quality": {"review": "Structural inspection and editorial triage; focused source excerpts read for selected ADAPT candidates; no execution score", "structural_evidence": ins.get("source_headings", entry.get("directory_headings", []))[:3]},
            "token_efficiency": {"source_word_count": words, "assessment": "Unmeasured" if words is None else ("Large entrypoint; load narrowly" if words > 2000 else "Moderate entrypoint; use relevant references" if words > 1000 else "Compact entrypoint"), "unit": "whitespace-separated words, not model tokens"},
            "reusability_and_overlap": "Original adaptation in existing or distinct local workflow" if decision == "ADAPT" else "External reference only; see practical_usefulness for scope/overlap decision",
            "tool_compatibility": context,
            "activation_scope": entry.get("description"),
            "real_world_execution_value": "Concrete source workflow accessed; effectiveness untested" if ins["source"]["accessed"] else "Mirrored workflow only; current original entrypoint missing",
            "supporting_resources": {"discovered": len(ins.get("supporting_paths_discovered", [])), "accessed": sum(x["accessed"] for x in ins.get("supporting_files", [])), "limit": "At most two linked local text resources; not every asset or script was reviewed"},
            "maintenance_and_reliability": "Snapshot source access/hash recorded; last commit age and runtime reliability not independently verified. Directory and current upstream may differ.",
            "licensing_and_redistribution": license_note,
            "integration": "Original concepts adapted; no third-party instructions copied" if decision == "ADAPT" else "Research only; no imported skill",
            "integration_targets": [TARGETS[entry["position"]]] if decision == "ADAPT" else [],
        }
    counts = dict(Counter(e["evaluation"]["decision"] for e in data["entries"]))
    data["summary"] = {"listed": len(data["entries"]), "detail_pages_accessed": sum(e["inspection"]["directory_page_accessed"] for e in data["entries"]), "original_sources_accessed": sum(e["inspection"]["source"]["accessed"] for e in data["entries"]), "decisions": {name: counts.get(name, 0) for name in ("ADOPT", "ADAPT", "REFERENCE", "SKIP")}}
    data["limitations"] = ["Default listed positions, not a verified popularity ranking", "Four directory detail pages unavailable; their descriptions come from the directory and source inspection is separately recorded", "audit-and-fix mirrored entrypoint inspected but exact current upstream entrypoint absent", "No upstream skill executed; no performance, security, or bug-free guarantee", "License detection is a research indicator, not approval to relicense third-party assets"]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# UI Skills: first 100 listed entries", "", "Research date: 2026-12-11. Source: [default directory](https://www.ui-skills.com/skills).", "", "## Ordering and evidence", "", "Positions preserve the first 100 skill links in the directory's default document order, starting with accessibility by addyosmani and ending with blur-glow by arla6ka. Link IDs 22–121 in the captured web-reader directory were consecutive skill entries. No sorting or popularity substitution was applied. The list is broadly alphabetical by displayed label, with aliases such as relationship-design appearing under its Agentic UX title. No numerical quality rank was exposed.", "", "The JSON catalogue retains descriptions, categories where visible, installation commands as observed, source paths, supporting-file checks, content hashes, license findings, and all ten evaluation dimensions. Names and authors are attribution, not endorsements. Descriptions below are short excerpts; the JSON preserves the extracted metadata description.", "", "**Verified access:** 100 directory entries; 96 detail pages; 99 exact-name/current reference sources. Four failed detail pages were recovered at the source level. audit-and-fix has a readable mirrored entrypoint but no matching current upstream file. Do not count it as an original-source inspection.", "", "**Classification:** " + ", ".join(f"{k}: {v}" for k, v in data["summary"]["decisions"].items()) + ". ADAPT means original synthesis of concepts, not vendored third-party text. No upstream skill is directly adopted.", "", "## Catalogue", "", "| Position | Skill / author | Description excerpt | Source | Categories | Decision |", "| --- | --- | --- | --- | --- | --- |"]
    def safe(value):
        return str(value or "Not available").replace("|", "\\|").replace("\n", " ")
    for entry in data["entries"]:
        desc = entry.get("description") or "Description unavailable"
        excerpt = desc[:180] + ("…" if len(desc) > 180 else "")
        src = entry.get("source_url") or entry["repository_url"]
        lines.append(f"| {entry['position']} | [{safe(entry['name'])}]({entry['skill_url']}) — {safe(entry['author'])} | {safe(excerpt)} | [source]({src}) | {safe(', '.join(entry['categories']))} | {entry['evaluation']['decision']} |")
    lines += ["", "## Per-entry evaluation", "", "These are editorial judgments, not benchmark scores. Exact word counts, original headings, supporting-file access, and license evidence are in the JSON. Runtime reliability remains unverified for every upstream skill.", ""]
    for entry in data["entries"]:
        ev = entry["evaluation"]
        lines += [f"### {entry['position']}. {entry['name']} — {entry['author']}", "", f"**{ev['decision']}.** {ev['practical_usefulness']}", "", f"Context: {ev['tool_compatibility']}. Entrypoint: {ev['token_efficiency']['source_word_count'] if ev['token_efficiency']['source_word_count'] is not None else 'unmeasured'} words. Linked supports accessed: {ev['supporting_resources']['accessed']}. License evidence: {ev['licensing_and_redistribution']}.", ""]
    lines += ["## Integration and limits", "", "See [integration map](integration-map.md) for each adapted concept and its local destination. The actual installable collection is listed in the [root README](../README.md), not this catalogue. No external package, MCP server, paid API, or upstream skill was installed as part of integration.", "", "Missing licensing evidence blocks direct import. MIT/Apache license texts found upstream do not automatically license photos, fonts, logos, datasets, or linked assets. blueprint-animation explicitly uses CC BY-NC 4.0 and remains research-only. Original NoSlopSkills text retains the root MIT license.", "", "Collection is a bounded snapshot. Re-running the inspection script refreshes source evidence from its external cache, not the directory ordering or human decisions. A new directory snapshot requires re-extraction and review. Source bodies are cached outside the checkout, never redistributed here."]
    (ROOT / "research/ui-skills-top-100.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(data["summary"], indent=2))


if __name__ == "__main__":
    build()
