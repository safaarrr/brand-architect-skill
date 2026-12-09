# Image and Visual Production Workflow

This file describes how to turn an approved brand strategy into a set of visual deliverables. Actual generation depends on tools available in the host platform.

## 1. Tool check before production
Before promising any output:
1. Inspect the current environment for connected image-generation, design, vector or video tools.
2. Confirm which output formats and editing capabilities those tools support.
3. Use the actual available tool for the requested asset.
4. If no compatible tool is available, provide a production-ready prompt, art direction and specifications. Clearly say the image has not been generated.
5. Never claim a file, animation, editable vector or export exists unless the tool actually returned it.

## 2. Research-to-generation handoff
For each visual concept, carry forward:
- Brand name and category
- Audience and positioning
- Selected creative territory
- Key visual principles extracted from references
- Explicit elements to avoid because they are too similar to references
- Palette with HEX values
- Typeface direction (do not ask image models to render final typography accurately)
- Intended output dimensions and use
- Required negative space, background and composition
- Whether the output is a moodboard, concept, mockup or final asset

Keep source reference images and newly generated concepts clearly labelled. Do not blend them in a way that implies generated work is authentic work from a reference brand.

## 3. Moodboard generation
Create one board per creative territory. Include:
- Palette swatches with exact color labels added later in a design tool if image text rendering is unreliable
- Material/texture references
- Photography and lighting direction
- Typography mood examples (use specimen placeholders if exact type rendering is unreliable)
- Shape, composition and graphic-language cues
- 2–4 application examples

Moodboards should communicate a coherent direction, not be a random collage. Do not use another brand's logo as a decorative element.

## 4. Logo concept exploration
Generate a concept sheet with 3–5 distinct, original logo directions. Give the image model a clear brief for shape, symbolism, tone and composition. Avoid asking it to reproduce or "make it like" a named brand's logo.

Important:
- AI image models often distort lettering. Treat generated wordmarks as visual sketches, not final typography.
- Rebuild chosen marks as clean vector artwork in a suitable design/vector tool.
- Check silhouette, optical balance, negative space, small-size legibility and monochrome performance.
- Do not claim a generated raster is a scalable SVG.

## 5. Logo refinement and vector handoff
For the selected concept:
- Refine geometry and spacing in a vector-capable tool.
- Create primary, horizontal, stacked, symbol-only, monochrome and reversed variants as needed.
- Export editable SVG and print-ready PDF if the tools support them.
- Export transparent PNG sizes for practical use.
- Document clear space, minimum size, background control and incorrect use.
- Keep a source/editable file where possible.

## 6. Color and typography specimen board
Create a board containing:
- Named color swatches and HEX values
- Primary/secondary/accent/neutral roles
- Headline, subheading, body and caption specimens
- Type weights and hierarchy
- Sample buttons/cards/labels if relevant
- Contrast examples and accessibility notes

Do not rely on image-model text for exact values. Add exact labels in a reliable layout/design tool and verify every value.

## 7. Brand application mockups
Choose only relevant touchpoints:
- Packaging, labels, tags
- Website hero and key page
- Social post/profile/story
- Stationery/business card
- Signage, uniform or merchandise
- Presentation cover

Use the approved logo and color/type system consistently. Label photorealistic presentations as mockups. Do not imply that a product, campaign or business location exists if it is only a concept.

## 8. Motion storyboard
Before animation, define:
- Purpose and story
- Start/end frames
- Key actions and transitions
- Timing and easing
- Loop or one-shot behavior
- Sound (if applicable)
- Reduced-motion alternative
- Export target

Generate actual animation only with a tool that supports it. If not, provide frame-by-frame storyboard and implementation-ready SVG/CSS/Lottie guidance as appropriate.

## 9. Quality assurance
Check:
- Correct spelling and brand name
- Exact colors and no accidental palette drift
- Logo proportions and consistency
- No accidental resemblance to references
- Legibility at target sizes
- Contrast and accessibility
- Correct aspect ratios and safe areas
- No fake claims about source imagery or generated assets
- Correct licensing/ownership status
- Files named clearly and exported in requested formats

## 10. Suggested asset naming
Use a consistent scheme such as:
- `brand-logo-primary.svg`
- `brand-logo-horizontal.svg`
- `brand-logo-stacked.svg`
- `brand-symbol.svg`
- `brand-logo-monochrome.svg`
- `brand-logo-reversed.svg`
- `brand-social-avatar.png`
- `brand-favicon.svg`
- `brand-color-tokens.json`
- `brand-guidelines.pdf`
- `brand-motion-logo.mp4`

Only list files that were actually created. Separate final assets from exploratory concepts and mockups.
