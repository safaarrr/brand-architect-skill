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

## Reference research
The skill uses two layers:
1. **Live project research:** fresh, category-specific research each time browsing is available. It should record actual source links and distinguish observed evidence from interpretation.
2. **Curated reference directory:** `references/curated-reference-library.md` lists useful starting points for brand case studies, inspiration, typography, color, accessibility and motion.

Pinterest is a discovery source, not proof of originality or ownership. If pins cannot be accessed, Claude must say so and ask for links/screenshots or provide exact search links. The skill must never pretend to have inspected a pin.

## Image generation
The skill describes how to create moodboards, logo explorations, palette/type boards and brand mockups. Actual image generation depends on the image/design tools available in the host environment and any connected integrations. The skill cannot independently add image-generation capability. It must never claim an image was generated if only a prompt was written.

## Originality and licensing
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
│   └── image-production-workflow.md
└── templates/
    ├── brand-brief.md
    └── brand-guidelines-outline.md
```
