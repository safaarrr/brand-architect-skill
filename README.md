# Brand Architect — Claude Skill

A research-led brand identity skill for Claude. It guides a complete branding workflow: discovery, live competitor research, Pinterest inspiration, curated reference discovery, brand strategy, original logo directions, color and typography systems, slogans, descriptions, motion identity, applications and brand guidelines.

## Install in Claude
1. Open this repository on GitHub and choose **Code → Download ZIP**.
2. In Claude, open **Customize → Skills**.
3. Choose **Create skill** / **Upload a skill** (wording may vary).
4. Upload the ZIP and enable the skill.

After repository updates, download and upload a fresh ZIP to Claude. Updating GitHub does not automatically update a previously uploaded Claude Skill.

## Use it
Try:
- "Create a complete brand identity for my specialty coffee brand. Research competitors and show me your sources."
- "Research premium skincare branding using official brand sites, Behance, Pinterest and design publications. Build three original creative directions."
- "Analyse these Pinterest references and create a distinct visual identity, not a copy."
- "Create original moodboards and logo concept sheets for this brand."
- "Build a complete brand book with logo rules, colors, typography, voice, motion and applications."
- "Create three distinct logo concepts, show me the concept board and wait for my selection."
- "Audit this SVG logo and prepare black, white and monochrome variants."

## Specialist logo-design workflow
Brand Architect now includes a focused logo-design process inside its wider brand strategy workflow:
- 8–12 distinct logo ideas, scored against relevance, distinction, simplicity, memorability and small-size viability.
- Three genuinely different concepts, presented for approval before the full logo kit (unless the user requests a one-pass delivery).
- Vector-first, black-and-white construction and iterative refinement.
- Small-size, monochrome, reversed, silhouette, contrast and optical-balance checks.
- Post-approval logo variants, favicon/app-icon guidance, usage rules and handoff checklist.

See:
- `references/logo-design-workflow.md`
- `references/logo-testing-checklist.md`

### Included logo utilities
- `scripts/logo/svg_audit.py` — dependency-free structural SVG checks (XML, viewBox, text, raster images, filters and declared paint values).
- `scripts/logo/export_variants.py` — creates basic black, white and optional monochrome SVG variants.

Run from the repository root:
```bash
python3 scripts/logo/svg_audit.py path/to/logo.svg
python3 scripts/logo/export_variants.py path/to/logo.svg --mono "#123456"
```

These are heuristic utilities, not a substitute for opening and visually inspecting every rendered export. Recoloring can affect complex SVGs and white cut-outs; inspect results before production use. Rendering PNGs and generating polished presentation boards still depends on tools available in the current environment.

## Reference research
The skill uses two layers:
1. **Live project research:** fresh, category-specific research each time browsing is available. It should record actual source links and distinguish observed evidence from interpretation.
2. **Curated reference directory:** `references/curated-reference-library.md` lists useful starting points for brand case studies, inspiration, typography, color, accessibility and motion.

Pinterest is a discovery source, not proof of originality or ownership. If pins cannot be accessed, Claude must say so and ask for links/screenshots or provide exact search links. The skill must never pretend to have inspected a pin.

## Image generation
The skill describes how to create moodboards, logo explorations, palette/type boards and brand mockups. Actual image generation depends on the image/design tools available in the host environment and any connected integrations. The skill cannot independently add image-generation capability. It must never claim an image was generated if only a prompt was written.

## Originality, attribution and licensing
The logo workflow and utility scripts in this repository are maintained as part of Brand Architect. Their approach was informed by a review of [Kaankiziltug's logo-design-skill](https://github.com/kaankiziltug/logo-design-skill), especially its concept checkpoint, vector-first process and logo testing/export ideas. This repository does **not** include its third-party SVG logo library or copy its original scripts. Refer to the upstream project for its own source, assets and license.

References are for learning design principles, not copying logos, slogans, artwork or distinctive trade dress. Verify font, stock-image and other asset licenses before commercial use. No trademark clearance is implied.

## Folder structure
```text
brand-architect-skill/
├── SKILL.md
├── README.md
├── references/
│   ├── curated-reference-library.md
│   ├── reference-analysis.md
│   ├── color-and-type-spec.md
│   ├── image-production-workflow.md
│   ├── logo-design-workflow.md
│   └── logo-testing-checklist.md
├── scripts/
│   └── logo/
│       ├── svg_audit.py
│       └── export_variants.py
└── templates/
    ├── brand-brief.md
    └── brand-guidelines-outline.md
```
