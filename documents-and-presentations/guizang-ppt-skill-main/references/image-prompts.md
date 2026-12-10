# GPT-M 2.0 Image Prompts

Used in Codex environments to generate accompanying presentation visuals for this skill. Prompts set the aesthetic tone rather than provide lengthy photographic essays. Determine image placement and slot aspect ratio before selecting an image type.

## General Rules

- Determine deck style first: Style A = Editorial Magazine × Electronic Ink; Style B = Swiss International Style / Swiss Style
- Style A aesthetic: Editorial Magazine × Electronic Ink; restrained, authentic, generous whitespace, optimized for horizontal web presentations
- Style B aesthetic: Swiss International Typographic Style; 12/16-column grid, Helvetica/Inter character, single high-saturation accent, sharp rectangles, hairline rules, extreme whitespace
- Text within infographics, charts, and redesigned screenshots must match the presentation language (English for English decks, Chinese for Chinese decks)
- Avoid cartoons, 3D renders, neon cyberpunk tropes, generic SaaS templates, over-decoration, or fake logos
- Images must leave quiet zones for overlaying titles or body copy; do not pack full-bleed detail edge to edge
- Images within the same slide or group must share identical aspect ratios, visual scale, and margin density
- Generated images are assets embedded inside slides, not standalone slides: do not generate headers, footers, slide numbers, title bars, badges, signatures, decorative frames, or slide chrome
- Save generated visuals into `images/` named `{slide-number}-{semantic-name}.{ext}`

## Aspect Ratio Selection

| Purpose | Recommended Ratio | HTML Slot |
|---------|-------------------|-----------|
| Chapter Cover / Full-bleed Hero Visual | 16:9 | `.frame-img.r-16x9` or hero background reference |
| Swiss Top Strip / Image Hero | 16:9 or 21:9 | P22 top visual cover / `.frame-img.r-21x9` |
| Left Text Right Image Hero | 16:10 or 4:3 | `.frame-img.r-16x10` / `.frame-img.r-4x3` |
| Infographic / System Architecture Diagram | 16:9 or 16:10 | `.fit-contain` for raw captures; fill container with `.frame-img.r-16x9` / `.frame-img.r-16x10` if regenerated |
| Screenshot Redesign / UI Contextual Visual | 16:10 or 21:9 | `.fit-contain` for raw captures; fill with `.frame-img.r-21x9` if regenerated for S15/S16 |
| Image-Text Thumbnail | 3:2 or 3:4 | `.frame-img.r-3x2` / `.frame-img.r-3x4` |
| Image Grid | Uniform horizontal | `.frame-img.h-22` / `.frame-img.h-26` |
| Small Panel Group | Uniform horizontal | `.frame-img.h-16` / `.frame-img.h-18` |

For infographics and screenshot redesigns derived from unconstrained sources, prioritize `fit-contain` to avoid clipping text. If regenerated with GPT-M 2.0 for a specific slot, generate matching ratios and fill the container completely. Documentary photos prioritize `cover` to maintain visual impact.

## Image Standardization Strategy

### A. Select Target Slot First

Never generate an image first and force it into a layout later. Decide the slot upfront:

1. Primary Visual: 16:9
2. Left Text Right Image: 16:10 or 4:3
3. Infographics / Screenshot Redesign: 16:9 or 16:10 with `fit-contain`
4. Multi-Image Grid / Panel Groups: Uniform height class; never mix heights within the same group

### B. Handling Raw User Images / Screenshots

Raw screenshot ratios are unpredictable; never treat them as final visual standards directly. Process in this order:

1. If original content requires high fidelity, read `screenshot-framing.md` and use CleanShot X programmatic framing: target ratio canvas + stylized background + scaled screenshot + semantic padding/alignment
2. If original ratio is close to the slot, place directly inside a uniform `.frame-img` with `cover` or `fit-contain`
3. If a UI capture is excessively long, split into 2-3 uniform regional panels; each panel uses the same height class
4. If original is too tall, narrow, or long and framing fails, regenerate to target ratio using "Screenshot Redesign / UI Contextual Visual"
5. If original image must be preserved as-is, place in uniform frame with `fit-contain` to preserve all text

### C. Prompt Suffix Constraints

Append this specification suffix to every image generation prompt:

```text
Output must be a [16:9/16:10/4:3/3:2] horizontal composition, subject centered with balanced margins, medium visual density, maintaining identical visual scale and margins as the group. Retain only the core graphic/visual content itself; do not generate headers, footers, titles, slide numbers, badges, signatures, decorative borders, ultra-long strips, vertical orientations, or irregular ratios.
```

When generating multiple images for the same slide, append:

```text
This is one image in a cohesive set. Maintain the exact same aspect ratio, element sizing, margins, line weights, and annotation density as the rest of the set.
```

## Type 1: Editorial Documentary Photography

Used to enhance on-site atmosphere, emotion, and real-world grounding.

```text
Generate a horizontal documentary photograph themed around: [Slide Concept]. Style resembles Fujifilm / Leica editorial documentary: natural light, low saturation, subtle film grain, authentic workplace or everyday setting, restrained with human warmth. Tailored for an editorial magazine × electronic ink presentation, leaving space for overlaid titles. No commercial stock staging, sci-fi interfaces, AI robots, logos, or watermarks. Output must be a [16:9/16:10/4:3] horizontal composition, subject centered with balanced margins, medium visual density. Retain only the core photograph itself without headers, footers, titles, slide numbers, badges, signatures, decorative frames, ultra-long strips, vertical formats, or irregular ratios.
```

## Type 2: Magazine-Style Infographics

Used to explain concepts, workflows, comparisons, and system relationships.

```text
Generate a horizontal magazine-style infographic explaining: [Concept / Workflow / Relationship]. Electronic ink aesthetic, primarily black/white/gray with minimal muted accent color, fine hairlines, grids, numbering, concise labels, generous whitespace. Text inside the graphic in [English/Chinese], kept short and legible. No cartoons, 3D renders, neon cyberpunk tropes, or generic SaaS template styles. Output must be a [16:9/16:10] horizontal composition, subject centered with balanced margins, medium visual density. Retain only the core infographic itself without headers, footers, titles, slide numbers, badges, signatures, decorative borders, ultra-long strips, vertical formats, or irregular ratios.
```

## Type 3: Workflow / Pipeline Diagrams

Used to clarify sequential processes from step A to B to C.

```text
Generate a horizontal workflow infographic illustrating: [Step 1] → [Step 2] → [Step 3] → [Result]. Style: editorial magazine × electronic ink with thin arrows, segmented numbering, concise annotations, restrained whitespace. Text within graphic in [English/Chinese]. Retain only the core process diagram itself without headers, footers, titles, slide numbers, badges, signatures, or decorative borders. Aspect ratio: 16:9.
```

## Type 4: Comparison Diagrams

Used for before / after, old vs. new models, or contrasting methodologies.

```text
Generate a horizontal comparison infographic with [Old Model] on the left and [New Model] on the right. Style evokes analytical diagrams in high-end independent journals: black/white/gray and one muted accent color, thin dividing rules, short labels, clear hierarchy. Text within graphic in [English/Chinese]. Retain only the core comparison diagram itself without headers, footers, titles, slide numbers, badges, signatures, or decorative borders. Aspect ratio: 16:9.
```

## Type 5: System Architecture Diagrams

Used for multi-role, multi-tool, and multi-module relationships.

```text
Generate a horizontal system relationship diagram illustrating how [Roles / Tools / Modules] connect. Electronic ink magazine style with nodes, fine lines, arrows, numbering, and brief annotations; structured layout with generous whitespace. Text within graphic in [English/Chinese]. Retain only the core relationship diagram itself without headers, footers, titles, slide numbers, badges, signatures, or decorative borders. Aspect ratio: 16:9.
```

## Type 6: Screenshot Redesign / UI Contextual Visuals

Used to transform screenshots, code, design files, or workspaces into unified visual assets.

```text
Generate a horizontal UI contextual visual redesigning [Screenshot / Interface / Workspace Content] into an editorial magazine aesthetic. Preserves the authentic feel of a real product workflow using paper background, hairline frames, grids, minimal callouts, and subtle shadows. Text within graphic in [English/Chinese], short and sharp. No real brand logos, flashy dashboards, neon gradients, or skeuomorphic excess. Output must be a 16:10 horizontal composition, subject centered with balanced margins, medium visual density. Retain only the core UI visual itself without headers, footers, titles, slide numbers, badges, signatures, decorative borders, ultra-long strips, vertical formats, or irregular ratios.
```

## Type 7: Big-Data Stat Posters

Used to emphasize a single crucial metric or minimal KPIs.

```text
Generate a horizontal big-data stat poster visual. Core number: [Number], Meaning: [Meaning]. Styled in an electronic ink magazine layout: oversized serif digits, brief annotations, hairline rules, whitespace, and authentic paper texture. Text within graphic in [English/Chinese]. Retain only the core data visual itself without headers, footers, titles, slide numbers, badges, signatures, or decorative borders. Aspect ratio: 16:9.
```

---

## Style B: Swiss International Style Prompting Rules

When using `assets/template-swiss.html` / `layouts-swiss.md`, prioritize this prompt suite designed for GPT-M 2.0, targeting registered layout slots (especially S22 Top Hero and S15/S16 Multi-Image Grids).

### Swiss Prompting Hard Rules

- Visual Anchors: International Typographic Style / Swiss modernism / Helvetica / Josef Müller-Brockmann / Massimo Vignelli
- Composition: Strict 12/16-column grid, asymmetric whitespace, left alignment, hairline rules, sharp rectangular modules
- Color: Strictly black, white, gray, and **one** theme accent (default Klein Blue IKB; substitute with Lemon Yellow / Green / Safety Orange if selected)
- Prohibited: Gradients, shadows, rounded corners, glassmorphism, neon, 3D renders, cartoons, SaaS templates, faux logos, decorative frames
- Never generate outer slide chrome inside images: no headers, footers, slide numbers, title bars, badges, signatures, or outer borders
- Keep UI / infographic text minimal and consistent in language; documentary photos should avoid text where possible
- Determine layout slot before generating: Single large visuals use `s22-hero-21x9`; multi-image grids use `s15-grid-21x9` or `s16-brief-21x9`
- 21:9 images must place core subjects inside the central 70% safe zone with generous margins; never push faces, key nodes, or UI text to edges

### Swiss Type 1: Documentary Photography / Case Study Hero

Used for S22 Image Hero to provide real-world grounding.

```text
Generate a 21:9 ultra-wide horizontal documentary photograph themed around: [Slide Concept]. Style is Swiss editorial documentary: high contrast, low saturation, calm and restrained, authentic office/urban/product setting, composition with extensive negative space, primary subject in the central 70% safe zone, tailored for the top hero strip of a Swiss International Style presentation. No AI robots, sci-fi interfaces, staged stock poses, logos, watermarks, or text. Retain only the core photograph itself without headers, footers, titles, slide numbers, badges, signatures, decorative borders, or slide frames.
```

### Swiss Type 2: Infographics / System Architecture Diagrams

Used to explain concepts, architectures, workflows, and separation of data/presentation.

```text
Generate a horizontal Swiss Style infographic explaining: [Concept / Workflow / System Relationship]. Features Helvetica/Inter sans-serif short labels, 12/16-column grid, rectangular modules, 1px hairline rules, black/white/gray and one [Klein Blue IKB / Lemon Yellow / Lemon Green / Safety Orange] accent. Text within graphic in [English/Chinese], each label ≤ 8 words. No gradients, shadows, rounded corners, 3D renders, cartoons, neon, or SaaS template clichés. Output ratio [21:9/16:10], subject centered with generous whitespace. Retain only the core infographic itself without headers, footers, titles, slide numbers, badges, signatures, decorative borders, or slide frames.
```

### Swiss Type 3: Screenshot Redesign / UI Contextual Visuals

Used to redraw captures, workspaces, code, and dashboards into unified Swiss visuals.

```text
Generate a horizontal UI contextual visual redesigning [Screenshot / Interface / Workspace Content] into Swiss International Typographic Style. Minimalist dashboard/workspace structure with sharp rectangular panels, hairline rules, 12-column grid, minimal [Klein Blue IKB / Lemon Yellow / Lemon Green / Safety Orange] accent, zero shadow, zero border-radius. Text within graphic in [English/Chinese], short and clear, no real brand logos. Output must be a 16:10 horizontal composition with medium density, tailored for `.frame-img.r-16x10.fit-contain`. Retain only the core UI visual itself without headers, footers, titles, slide numbers, badges, signatures, decorative borders, or slide frames.
```

### Swiss Type 4: Multi-Image Grid Assets

Used for S15/S16 grid adaptations when generating 2-6 images side by side.

```text
Generate a horizontal evidence visual themed around: [Evidence A/B/C]. This is one image in a Swiss Style set; maintain sharp rectangular modules, black/white/gray palette, single [Klein Blue IKB / Lemon Yellow / Lemon Green / Safety Orange] accent, identical margins, identical line weights, and uniform visual scaling. Text within graphic in [English/Chinese] with concise labels. Output must be a [21:9/16:10] horizontal composition tailored for uniform S15/S16 image slots. Retain only the core image itself without headers, footers, titles, slide numbers, badges, signatures, decorative borders, or slide frames.
```

### Swiss Type 5: Minimalist Charts / Data Blocks

Used for S21 or S15/S16 small data explanatory visuals.

```text
Generate a horizontal Swiss Style data visual. Core metric: [Number / Comparison / Ranking], Meaning: [Explanation]. Features oversized sans-serif digits, 1px hairline rules, sharp rectangular color blocks, black/white/gray and one [Klein Blue IKB / Lemon Yellow / Lemon Green / Safety Orange] accent, styled like a Swiss modernist poster data layout. Text in [English/Chinese], keeping only essential labels. No gradients, shadows, rounded corners, 3D, or decorative frames. Ratio: [16:9/16:10]. Retain only the core data graphic itself without headers, footers, titles, slide numbers, badges, signatures, or slide frames.
```
