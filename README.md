# Brand Architect — Claude Skill

A research-led brand identity skill for Claude. It guides Claude through brand discovery, competitor/reference analysis, Pinterest inspiration research, brand strategy, original logo concepts, color and typography systems, slogans, descriptions, motion identity, applications and brand guidelines.

## Install in Claude
1. Download this repository as a ZIP (GitHub → **Code** → **Download ZIP**).
2. In Claude, open **Customize → Skills**.
3. Choose **Create skill** / **Upload a skill** (wording may vary).
4. Upload the ZIP and enable the skill.

Claude's interface and supported upload options can change. Follow the current instructions shown in Claude.

## Use it
Try:
- "Create a complete brand identity for my new specialty coffee brand."
- "Research premium skincare branding and build three original creative directions."
- "Use these Pinterest references to create a distinct visual identity, not a copy."
- "Create a brand book with logo rules, colors, typography, voice and motion."

## Research and reference note
The skill instructs Claude to use Pinterest and web references only when it can actually access them. If Pinterest access is unavailable, Claude should provide search phrases/links or ask you to share pins/screenshots. References are for analysis and inspiration, not copying.

## Folder structure
```text
brand-architect-skill/
├── SKILL.md
├── README.md
├── references/
│   ├── reference-analysis.md
│   └── color-and-type-spec.md
└── templates/
    ├── brand-brief.md
    └── brand-guidelines-outline.md
```
