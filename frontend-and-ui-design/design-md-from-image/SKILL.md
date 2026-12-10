---
name: design-md-from-image
description: Generate a complete, exhaustive DESIGN.md design system file from one or more reference images (UI screenshots, mockups, Figma exports, brand style guides, mood boards, wireframes). Extracts every design token — colors, typography, spacing, grid, shadows, motion, icons, and full component states/variants — into YAML front matter plus prose sections with rationale. Trigger whenever a user uploads a design image and wants it documented, reverse-engineered, or turned into tokens or a design spec, even on a casual upload with only a hint of wanting the design built from or written up.
---
 
# Design.md from Image — Full Extraction
 
Generate the most complete, production-ready `DESIGN.md` possible by exhaustively analyzing one or more reference images. Leave nothing on the table.
 
## Input
 
- One or more images: UI screenshots, mockups, Figma exports, brand style guides, mood boards, wireframes, or layout sketches
- Multiple images → synthesize into **one unified DESIGN.md** (treat as different views of the same system)
- If dark + light mode variants are both present → extract both as token splits
---
 
## Uncertainty handling
 
Every token gets a confidence annotation. Never leave a token empty, write `TBD`, or omit a section — annotate instead:
 
| Confidence | Annotation | When to use |
|---|---|---|
| Confident | *(none)* | Clear, readable value |
| Reasonable guess | `# ~approx` | Estimated from visual proportion |
| Convention default | `# ~convention` | Inferred from design era / best practice |
| Genuinely unknowable | `# ~unknown` | Verify in source file |
 
This table is the single source for annotation rules — apply it at every step below rather than re-deriving it.
 
---
 
## Analysis Protocol
 
Work through every layer in this exact order. A layer that "seems absent" still gets inferred from context, not skipped — the completion criterion below each step is what "done" means; don't move on until it's met. Full YAML schemas and worked examples for each layer live in `TOKENS.md` — open the matching section when you reach that step.
 
---
 
### Step 1 — Brand Impression → `## Overview`
 
Do one full read of the image(s) before touching a single value: mood & personality (minimal, editorial, brutalist, warm, clinical, playful, corporate, futuristic, retro...), target audience signal, dominant visual metaphor, emotional response, design era/influence (Material, Fluent, Apple HIG, Swiss/International, Bauhaus...), and density (information-dense vs. airy).
 
**Done when:** every one of those six angles has an explicit answer, even a one-word one.
 
---
 
### Step 2 — Color System → `## Colors` + YAML `colors:`
 
Extract every distinct color role in hex `#RRGGBB`. Schema and full token list (required: `primary`, `secondary`, `tertiary`, `neutral`; extract-if-present: `surface`, `surface-variant`, `on-primary`, `on-surface`, `error`, `success`, `warning`, `info`, `muted`, `overlay`, `border`, `border-focus`) → `TOKENS.md#colors`.
 
**Done when:** all four required roles have a value and every optional role visible in the image is captured.
 
---
 
### Step 3 — Gradients → `## Gradients` + YAML `gradients:`
 
Look for gradient use in backgrounds, CTAs, cards, text, or borders. Schema → `TOKENS.md#gradients`.
 
**Done when:** every gradient in the image is captured with type/angle/stops/usage, or — if none exist — the prose notes "flat color system, no gradients used."
 
---
 
### Step 4 — Typography System → `## Typography` + YAML `typography:`
 
Identify every distinct type level (most systems have 9–15: display, h1–h4, body-lg/md/sm, label-lg/md/sm, caption, overline, code, button, link). Schema, token fields, and inference rules (baseline size, modular scale, weight-from-stroke, letter-spacing conventions) → `TOKENS.md#typography`.
 
**Done when:** every type level visible in the image has all applicable fields (fontFamily, fontSize, fontWeight, lineHeight, letterSpacing, textTransform, fontFeature) filled or annotated per Uncertainty handling.
 
---
 
### Step 5 — Spacing Scale → `## Layout` + YAML `spacing:`
 
Identify the base unit (4px or 8px grid is standard) and derive the full scale. Schema → `TOKENS.md#spacing`.
 
**Done when:** the scale is derived end-to-end from the base unit and the grid type (4pt/8pt/irregular) is named.
 
---
 
### Step 6 — Grid System → `## Grid` + YAML `grid:`
 
Extract columns, gutter, margin, breakpoints, max-width. Schema → `TOKENS.md#grid`.
 
**Done when:** the grid is captured, and if it's a sidebar layout, sidebar width, main content width, and mobile-collapse behavior are all noted.
 
---
 
### Step 7 — Shadows & Elevation → `## Elevation & Depth` + YAML `shadows:`
 
Examine every elevated element (cards, modals, dropdowns, tooltips, buttons). Schema → `TOKENS.md#shadows`.
 
**Done when:** every distinct elevation level visible has offsetX/offsetY/blur/spread/color, or — if the design uses flat/tonal depth instead — prose describes that approach.
 
---
 
### Step 8 — Border System → `## Borders` + YAML `borders:`
 
Look at every stroked element for width, style, and color roles. Schema → `TOKENS.md#borders`.
 
**Done when:** width, style, and color are each captured for default, focus, and error states where visible.
 
---
 
### Step 9 — Opacity Scale → `## Opacity` + YAML `opacity:`
 
Look for disabled states, overlays, hover fades. Schema → `TOKENS.md#opacity`.
 
**Done when:** every distinct opacity level in use (disabled, muted, overlay, scrim, hover) has a value.
 
---
 
### Step 10 — Z-Index Scale → YAML `z-index:`
 
Infer layer stacking from what's visible (tooltips above modals, modals above overlays, etc.). Schema → `TOKENS.md#z-index`.
 
**Done when:** every stacked layer type visible in the image has a relative position in the scale.
 
---
 
### Step 11 — Shape Language → `## Shapes` + YAML `rounded:`
 
Measure or estimate corner radii on every element type. Schema → `TOKENS.md#rounded`.
 
**Done when:** the radius scale is captured and any per-element-type variation (e.g. cards use `lg`, buttons use `full`) is noted.
 
---
 
### Step 12 — Motion & Animation → `## Motion` + YAML `motion:`
 
Even from static images, infer motion from design conventions, hover-state hints, or annotations. Schema and duration/easing conventions → `TOKENS.md#motion`. Mark inferred-from-convention tokens `# ~convention` per Uncertainty handling.
 
**Done when:** duration, easing, and transition tokens are all populated (by convention default if nothing explicit is visible).
 
---
 
### Step 13 — Icon System → `## Icons` (prose only)
 
Observe style (outlined/filled/duotone/rounded/sharp), size scale, stroke width, library guess (Lucide, Heroicons, Phosphor, Material Symbols, Feather, Tabler), color usage, and text alignment. No YAML.
 
**Done when:** all six angles above have an explicit answer.
 
---
 
### Step 14 — Layout Structure & Wireframe Anatomy → `## Layout Structure`
 
Document page regions, navigation pattern, content pattern, responsive behavior, key UI zones, and wireframe intent (if applicable). Produce an ASCII wireframe diagram. Example diagram → `TOKENS.md#layout-structure`.
 
**Done when:** every page region visible has a labeled place in the ASCII diagram.
 
---
 
### Step 15 — Component Deep Extraction → `## Components` + YAML `components:`
 
For **every visible component**, extract the full token set across all states (default, hover, active/pressed, focus, disabled, error, loading, selected/checked) and variants (size: sm/md/lg; style: primary/secondary/ghost/destructive/outline). Sub-component checklist, YAML structure, and common-component list → `TOKENS.md#components`.
 
**Done when:** every component visible in the image is listed, and for each, every state and variant actually shown (not every state exists for every component) has its own token block.
 
---
 
### Step 16 — Dark / Light Mode Splits → `## Color Schemes` + YAML `color-schemes:`
 
If both modes are visible, extract both as token splits. Schema → `TOKENS.md#color-schemes`.
 
**Done when:** both modes are captured if both are present; if only one is visible, it's extracted and the other is explicitly noted as undefined.
 
---
 
## Output File Structure
 
The markdown section order follows Steps 1–16 above, closing with `## Do's and Don'ts`. `## Color Schemes` is included only if both modes are visible. The YAML front matter carries one key per token category (`colors`, `gradients`, `typography`, `spacing`, `grid`, `shadows`, `borders`, `opacity`, `z-index`, `rounded`, `motion`, `components`, `color-schemes`) plus `version`, `name`, and `description` — full frontmatter template → `TOKENS.md#output-file-structure`.
 
---
 
## Section Writing Guide
 
- **Overview**: 3–5 sentences. Brand personality, aesthetic intent, audience, emotional goal.
- **Colors**: Bold token name + hex + one-sentence role. End with YAML.
- **Gradients**: Where/why gradients appear. End with YAML (or note absence).
- **Typography**: Type hierarchy narrative — what each level does, why those font choices. End with YAML.
- **Layout**: Grid philosophy, spacing rhythm, base unit rationale. End with spacing + grid YAML.
- **Elevation & Depth**: Depth strategy — shadows vs. tonal, light source. End with shadow YAML.
- **Borders**: Stroke usage pattern. End with border YAML.
- **Opacity**: Where opacity provides UI feedback. End with opacity YAML.
- **Z-Index**: Layering philosophy. End with z-index YAML.
- **Shapes**: Corner radius language and brand signal. End with rounded YAML.
- **Motion**: Animation philosophy (snappy vs. deliberate, spring vs. linear). End with motion YAML.
- **Icons**: Style, size, library, usage rules. Prose only.
- **Layout Structure**: Full structural breakdown + ASCII wireframe diagram.
- **Components**: One-line description per component. End with full YAML.
- **Do's and Don'ts**: 6–10 alternating Do/Don't rules covering color limits, type mixing, contrast, spacing consistency, component usage.
---
 
## Final Step
 
1. Save output as `DESIGN.md`
2. Present the file to the user
3. If ambiguities exist across multiple images → add a `> **Synthesis Notes:**` blockquote at the very top (before YAML front matter) listing conflicts and how you resolved them