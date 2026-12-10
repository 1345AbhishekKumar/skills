# Screenshot Framing Semantic Rules

Used to process user-provided product screenshots, web captures, code screenshots, and design files into presentation asset dimensions matching template slots. The goal is CleanShot X style "centered screenshot + background framing + standardized aspect ratio", avoiding unnecessary redrawing with GPT-M 2.0 by default.

## Priority Order

1. **Programmatic Adaptation First**: When screenshot content, copy, and UI details require high fidelity, do not redraw. Create a target aspect ratio canvas and place the proportionally scaled original screenshot inside.
2. **GPT-M 2.0 for Structural Redesign Only**: Use "Screenshot Redesign / UI Contextual Visuals" only when the original capture is too long, too narrow, too cluttered, or requires conceptual or contextual framing.
3. **Template Slots Lead**: Establish slide layout and image slot aspect ratios first before selecting screenshot framing parameters.

## Pre-flight Clarification

In main workflow Step 1, whenever the user might provide screenshots, clarify:

- In which folder are the screenshots located? Do they include web pages, apps, code, dashboards, design mockups, or legacy slides?
- Should these screenshots be **high-fidelity displays**, **uniformly framed**, **redesigned into UI contextual mockups**, or handled via a mixed approach?
- Which layout slots will they occupy: 21:9 top visual, 16:10 hero, 4:3 side panel, 1:1 square, or multi-image grid?
- Must all text and numbers be preserved? Are there sensitive details (account names, avatars, internal project names) to redact?
- Should composition be centered, top-left, bottom-right, or determined dynamically based on slide layout?

In Claude Code, clarify using Ask Question / `ask_question`; in Codex, clarify directly via normal conversation without calling Ask Question.

## Processing Pipeline

1. **Match Layout**: Select template layout based on content to determine screenshot slot dimensions and aspect ratios.
2. **Choose Approach**:
   - High fidelity needed: Programmatic adaptation without redrawing screenshot.
   - Unified visuals without modifying content: Programmatic adaptation + themed background canvas.
   - Original unreadable or conceptual framing needed: GPT-M 2.0 screenshot redesign.
3. **Select Background**: Prioritize built-in background assets; do not generate arbitrary new backgrounds for every individual screenshot.
4. **Composite Screenshot**: Create target ratio canvas, apply background with cover fill, and place the scaled screenshot according to `padding` and `alignment`.

Do not crop screenshot content by default. Use cover cropping only when the screenshot has been specifically regenerated for the target slot or the user explicitly approves cropping.

## Semantic Parameters

Determine these 7 parameters before processing each screenshot:

| Parameter | Options | Rationale |
|---|---|---|
| `ratio` | `21:9` / `16:10` / `16:9` / `4:3` / `1:1` | Matches template image slot, not raw screenshot dimensions |
| `background` | `plain` / `gradient` / `wallpaper` / `blurred` / `grid` / `paper` | Follows active presentation style and theme |
| `padding` | `compact` / `standard` / `spacious` | Standard for normal screenshots; spacious for dense/tall captures; compact for multi-image groups |
| `inset` | `none` / `subtle` / `balanced` | Balanced when screenshot needs separation from background; none/subtle for Swiss style |
| `shadow` | `none` / `soft` / `editorial` | Style A supports soft/editorial; Style B defaults to none |
| `corners` | `square` / `small` / `medium` | Style B uses square; Style A uses small/medium |
| `alignment` | `center` / `top-left` / `top-right` / `bottom-left` / `bottom-right` | Follows slide composition, not always strictly centered |

## Style Mapping

### Style A · Editorial Magazine

- Background: `paper` / `blurred` / low-saturation `gradient`
- Texture: Paper grain, subtle ink wash, film grain, warm white, low contrast
- Screenshot: Subtle rounded corners and soft shadows permitted; avoid looking like generic SaaS marketing cards
- Background Assets: Prioritize 16:9 crop-safe WebP under `assets/screenshot-backgrounds/style-a/` matching current theme; crop to slot during composition
- Recommended Semantics:

```text
ratio:16:10, background:paper, padding:standard, inset:balanced, shadow:editorial, corners:small, alignment:center
```

### Style B · Swiss International Style

- Background: `plain` / `grid` / `dot-matrix`
- Color: Only the active anchor accent color permitted as a low-percentage subtle touch; no large vibrant blocks
- Screenshot: Sharp right angles, zero shadow, zero rounded corners, minimal hairlines or top accent line
- Background Assets: Prioritize 16:9 crop-safe WebP under `assets/screenshot-backgrounds/style-b/` matching current accent color; use single accent only, no color mixing
- Recommended Semantics:

```text
ratio:21:9, background:grid, padding:standard, inset:subtle, shadow:none, corners:square, alignment:center
```

## Background Subtlety Rules

Screenshot backgrounds serve as neutral foundations, not hero visuals.

- When `alignment` is dynamic, the center and all four corners of the background must remain quiet and free of vibrant color patches.
- If a screenshot sits in the bottom-right, the bottom-right background area must have no strong color blocks; same applies to other positions.
- In Swiss style, anchor accents should occupy only `5%-8%` visual weight as faint lines, dot matrices, or subtle geometric fields; never generate loud solid stripes or neon gradients.
- Backgrounds must never contain text, logos, icons, people, devices, borders, distinct focal subjects, or directional compositions.
- Backgrounds must be crop-safe: cropping to `21:9`, `16:10`, `4:3`, or `1:1` must never reveal awkward truncation artifacts.

## Built-in Theme Background Assets

This Skill bundles pre-generated background assets. **Prioritize using these assets** rather than generating new backgrounds in real-time. Only generate new backgrounds if the user requests a novel style, an active theme lacks assets, or the background mismatches content.

Backgrounds are programmatically composited into screenshots. Never treat background images as full slides; backgrounds must never contain titles, footers, borders, logos, figures, or focal subjects.

### Style A · 5 Theme Backgrounds

| Theme | Built-in Asset | Background Semantics |
|---|---|---|
| Ink Classic | `assets/screenshot-backgrounds/style-a/monocle-classic.webp` | Monochromatic paper texture, soft shadow, fine grain |
| Indigo Porcelain | `assets/screenshot-backgrounds/style-a/indigo-porcelain.webp` | Low-saturation indigo wash, paper gradient, subtle noise |
| Forest Ink | `assets/screenshot-backgrounds/style-a/forest-ink.webp` | Blurred botanical shadow, muted forest green, paper grain |
| Kraft Paper | `assets/screenshot-backgrounds/style-a/kraft-paper.webp` | Warm kraft paper tone, light ink wash, vintage print grain |
| Dune | `assets/screenshot-backgrounds/style-a/dune.webp` | Sand/gray gentle gradient, low contrast, quiet whitespace |

### Style B · 4 Theme Backgrounds

| Theme Color | Built-in Asset | Background Semantics |
|---|---|---|
| IKB Blue | `assets/screenshot-backgrounds/style-b/ikb-dot-gradient.webp` | Dot matrix + low-contrast blue gradient; avoids bright solid blocks |
| Lemon Yellow | `assets/screenshot-backgrounds/style-b/lemon-grid.webp` | Pure grid + sparse dot matrix; yellow used only as subtle thin lines/dots |
| Lemon Green | `assets/screenshot-backgrounds/style-b/lemon-green-dot-shadow.webp` | Dot matrix + subtle shadow field; green as faint ambient touch |
| Safety Orange | `assets/screenshot-backgrounds/style-b/safety-orange-halftone.webp` | Modular halftone dot matrix + dark tone shadow; low orange ratio |

All built-in backgrounds are 1920×1080 resolution 16:9 WebP files. When compositing, apply background to canvas with cover fit, then crop to target screenshot slots (`21:9` / `16:10` / `4:3` / `1:1`). Background corners must remain quiet.

## Screenshot Type Decision Guide

| Source Material | Recommended Treatment |
|---|---|
| Standard Web / App / Desktop captures | Programmatic framing to target slot ratio |
| Critical UI details require clarity | Programmatic framing with `fit-contain`, no redrawing |
| Long scrolling webpage captures | Crop key section or split into 2-3 uniform panels |
| Extremely narrow / tall captures | Try `spacious + side alignment` first; redesign if still unreadable |
| Code captures | Style A uses paper background; Style B uses light grid; text must remain sharp |
| UI contextual mockups for concept talks | Redesign using GPT-M 2.0 |

## Prompts for Generating Backgrounds

Use this section only when new background assets are needed. Standard screenshot framing should directly use the built-in assets above.

### Style A Background

```text
16:9 crop-safe screenshot background for an editorial magazine / e-ink PPT system. Warm off-white paper texture, subtle ink wash, fine film grain, low contrast, quiet center and quiet corners, no text, no logo, no objects, no border, no focal subject. Suitable for cropping to 21:9, 16:10, 4:3, or 1:1.
```

### Style B Background

```text
16:9 crop-safe screenshot background for a Swiss International Style PPT system. Pure off-white base, ultra-subtle 16-column grid and sparse dot matrix, one accent color only: [theme color], used at very low opacity as thin lines or tiny dots, no large bright color blocks. Quiet center and quiet corners, no text, no logo, no objects, no border, no focal subject. Suitable for cropping to 21:9, 16:10, 4:3, or 1:1.
```
