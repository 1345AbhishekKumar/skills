# Swiss Layout Lock

This document defines the hard constraints for the Swiss theme. Its purpose is not to stifle inspiration, but to prevent generated decks from "looking vaguely Swiss while deviating completely from the base template."

## Golden Source

The layout benchmark is `assets/template-swiss.html` in this repository (derived from the author's reference deck; S01-S22 registered here serve as the layout snapshot).

When generating Swiss theme presentations, unless the user explicitly requests experimental layouts, select only from the 22 registered layouts below. New cover/closing slides may use the skill's IKB ASCII versions, but body slides must come from these 22 layouts.

## Pre-Generation Hard Rules

1. Every body slide must select a registered layout and declare `data-layout="Sxx"` on the `<section>`.
2. Improvising unregistered structures like `P23/P24` outside the original 22P is strictly forbidden. For single images, prioritize `S22 Image Hero`; for multiple images, adapt the original `S15/S16` card grid skeletons rather than inventing new evidence boards. The only registered interactive extension is `S08 + Swiss Map Component`, detailed in `references/swiss-map-component.md`.
3. Top Chinese titles default to left alignment along the upper-left content axis. Except for original statement/split layouts like `S03/S09/S10`, do not center main titles horizontally.
4. SVGs are strictly responsible for geometric lines, circles, arrows, and paths. Never place visible text in SVGs; place all text labels in HTML grids, cards, or captions.
5. Image slots and image generation aspect ratios are tightly coupled. Determine layout and slot before generating images.

## Registered Layouts

| ID | Original Page | Name | Mandatory Skeleton | Image Rules |
|---|---:|---|---|---|
| S01 | 01 | Index Cover | 3-row `cover-row`, large left numbers, large right titles | None |
| S02 | 02 | Vertical Timeline + KPI | Top left-aligned title, middle `.timeline-v`, bottom `.kpi-row-4` | None |
| S03 | 03 | Split Statement | `.slide.split` dual half-screen, giant left text, right gray background explanation | None |
| S04 | 04 | Six Cells | Top left-aligned title, bottom `.sub-grid-3-2` 6 cards | Card interiors can hold small icons; no large images |
| S05 | 05 | Three Layers | Top left-aligned title, bottom `.stack-row` 3 major blocks | None |
| S06 | 06 | KPI Tower | Left title + right description, bottom unequal-height KPI towers | None |
| S07 | 07 | Horizontal Bar | Left-aligned title, horizontal bar chart | None |
| S08 | 08 | Duo Compare | `.duo-compare` 2 columns + center rule | None; geographic/route content can use `S08 + Swiss Map Component` in right slot |
| S09 | 09 | Dot Matrix Statement | Large statement + dot matrix accent | None |
| S10 | 10 | Split Closing | `.slide.split` giant left text, right list | None |
| S11 | 11 | Horizontal Timeline | Original `grid-template-columns:auto 1fr` header + `.timeline-h` | None |
| S12 | 12 | Manifesto + Ink Banner | Large statement + bottom full-bleed ink banner | None |
| S13 | 13 | Three Forces | Left ink hero block + right 3 cards | None |
| S14 | 14 | Loop Form | Left 4-step list + right geometric loop | No SVG text; use HTML labels |
| S15 | 15 | Matrix + Hero Stat | Top left-aligned title, middle 6×2 matrix, bottom giant stat | Can adapt matrix for multiple images; uniform `21:9` in group |
| S16 | 16 | Multi-card Brief | Top left-aligned title, bottom 3×2 micro cards | Can adapt cards for images; uniform `21:9` in group |
| S17 | 17 | System Diagram | Top left subtitle + right paragraph, middle geometric diagram, bottom 3-col explanation | No SVG text; use HTML labels |
| S18 | 18 | Why Now | 3-column progression + bottom giant stat | None |
| S19 | 19 | Four Cards | Top blue line + 4 equal columns | None |
| S20 | 20 | Stacked KPI Ledger | Vertical ledger-style giant stats | None |
| S21 | 21 | Tech Spec Sheet | Large title + 3 KPIs + bottom-right vertical line matrix | None |
| S22 | 22 | Image Hero | Top full-width image + top-left white title block + bottom 3-col KPIs | Primary image generated at `21:9`, subject in central safe zone |

## Registered Extension Components

### S08 + Swiss Map Component

- Use Cases: Geography, history, urban routes, branch/campus/event points, relationship networks between historical figures.
- Layout Identity: Retains `data-layout="S08"`; not a new body layout.
- Page Structure: Top left-aligned title + Left relationship/explanation cards + Right MapLibre map card.
- Marker Structure: Dot + line + HTML card; SVGs only draw fallback relationship lines with no text.
- Interactive Controls: Top-right must feature `+` / `-` / `DRAG`; scroll zoom and drag pan are disabled by default to prevent triggering slide transitions.
- Detailed code and data contracts are documented in `references/swiss-map-component.md`.

## Image Slot Rules

### S22 · Hero Strip

- Generation Ratio: `21:9`
- Purpose: On-location photos, product settings, UI contextual scenes.
- Generation prompt must contain: `21:9 ultra-wide strip`, `subject centered in the safe middle area`, `no title, no footer, no page chrome, no logo, no border`.
- HTML container must use the original S22 top full-width skeleton; do not change to a standard centered image.
- Photos use `object-fit:cover;object-position:center 35%`. For portraits/meeting scenes, do not use `top center`.
- If infographics/UI captures are placed in S22, regenerate them close to `21:9` and use `object-fit:contain` or ensure core content is within the central 70% safe zone.

### S15/S16 · Multi Image Grid

- Generation Ratio: Uniform `21:9` or uniform `16:10`; do not mix.
- Images in the same group must share uniform height, width, and container background.
- Image slots must snap to the original card grid; do not let images dictate their own arbitrary dimensions.
- If images are regenerated for slots `s15-grid-21x9` / `s16-brief-21x9`, containers must use `.frame-img.r-21x9` to fill the slot; do not add `.fit-contain`, and do not use fixed short `height:18vh` slots that compress long images.
- `.fit-contain` is reserved for user screenshots or text-dense captures that strictly require original aspect ratios; once regenerated, images must match slot ratios and fill the container.
- If original screenshot dimensions are unpredictable, perform programmatic ratio adaptation following `references/screenshot-framing.md`; only regenerate with GPT-M 2.0 when long scrolls, narrow slices, or structural redesigns are needed.

## Prohibited List

- Prohibit `text-align:center` on top Chinese main titles.
- Prohibit writing top titles into the right 7.8fr column, creating visual centering.
- Prohibit unregistered body layouts: e.g., improvised `Swiss Image Split`, `Evidence Grid`, or custom three-circle diagrams.
- Prohibit gray-background image containers wrapping white-background infographics.
- Prohibit visible text `<text>` inside SVGs.
- Prohibit default `object-position:top center` for photos.

