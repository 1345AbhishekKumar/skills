---
name: sticker
description: 'Create custom die-cut stickers with transparent backgrounds. Use when user says create a sticker, make a sticker, design a sticker pack, sticker set, die-cut decal, laptop sticker, phone sticker, or wants kawaii, vintage, or logo stickers. Differentiator: encodes shape psychology, small-scale legibility, and self-sufficient color contrast for production-ready stickers.'
---

# Sticker

Create production-ready stickers that work on any surface at 2-4 inches.

## Quick start

User: "make a sticker of a sleepy cat astronaut"

Agent does:
1. Parse: subject=cat astronaut, style=default (clean vector), shape=custom contour die-cut, text=none
2. Build prompt: `sleepy cat astronaut, custom contour die-cut sticker, transparent background, thick 2pt outline, high luminance contrast, single focal point, centered, no square background`
3. Generate:
```python
# conversation: [{"text": "sleepy cat astronaut, vintage rubber-hose style, custom contour die-cut sticker, transparent background, thick outline, high contrast, centered"}]
container.image_gen(conversation=[{"text": "sleepy cat astronaut, vintage rubber-hose style, custom contour die-cut sticker, transparent background, thick outline, high contrast, centered, no background, die-cut edge"}], output_dir="/mnt/data/gallery/")
```
4. Validate: transparency exists, grayscale legibility, 2-inch readability

## Workflow

### 1. State-check and intake
Gather these, ask only if missing and critical:
- **Subject**: what is the sticker of
- **Style**: vintage/rubber-hose, cyber-core, minimalist line-art, watercolor wash-out, or clean vector (default)
- **Shape**: organic blob, rigid geometric, classic circle/oval, custom contour die-cut (default)
- **Text**: any wording to integrate
- **Vibe**: playful, stable, friendly, tangible

If user gives only subject, default to custom contour die-cut + clean vector + high contrast.

### 2. Apply visual principles

**Shape Psychology (choose border meaning):**
- Organic blob: playful, soft, whimsical, informal. Irregular fluid perimeter, gentle movement. Best for hand-drawn, kawaii, character art.
- Rigid geometric: orderly, stable, precise, modern. Sharp corners, clean edges. Best for tech, logos, informational.
- Classic circle/oval: friendly, safe, balanced, approachable. Continuous curve. Best for mascots, inclusive messaging.
- Custom contour die-cut: tangible, immersive, discreet. Border matches subject outline exactly. Best for product, detailed illustration, strong peel-ability illusion. Default.

**Visual Hierarchy & Scaling for 2-4 inches:**
- Line weight: minimum 1pt, prefer 1.5-2pt for small stickers. Thin lines disappear.
- Negative space: generous macro space around focal point, adjust micro space (tracking/kerning) so letters don't merge.
- One focal point: largest, highest contrast, centered. Test at actual print size.

**Color Strategy - self-sufficient light:**
- Must pop on dark laptop, glossy phone, textured bottle. Do not rely on background.
- Maximize luminance contrast. Test: convert to grayscale, does it still read? Aim for WCAG 4.5:1 for text.
- Favor saturated bold colors over pastels. If dark background risk, add white halo outline.
- One bold accent on neutral works better than many competing hues.

**Typography Integration:**
- Treat text as illustration, not label. Kern, warp to follow shape, overlap with graphics for depth.
- Match font personality to style: doodle font for blob, geometric sans for rigid, rounded for circle.
- For minimalist line-art: render words as single-line drawings using same stroke language.

**Compositional Framing (2D illusion of depth):**
- Extended bleed: let background/texture go beyond trim to imply larger world
- Flush bleed / floating: background to edge, subject slightly inset for hover effect
- Overlapping elements: front/behind to create hierarchy
- Faux-shading: halftone, gradient, varied line weight for volume

### 3. Generate

Always generate on transparent background. Stickers are overlay assets.

Prompt pattern:
```
[subject], [style direction], [shape type] sticker, transparent background, die-cut contour, [color notes], [line weight notes], [composition notes], centered, no square background, high detail vector
```

Examples:
- `friendly capybara drinking boba, organic blob shape, kawaii watercolor wash-out, transparent background, soft blurred edges, translucent layers, die-cut`
- `cyber-core skull with glitch effect, rigid geometric sticker, transparent background, neon pink cyan on black, sharp angular forms, thick outline`
- `minimalist line-art mountain, circle sticker, transparent background, clean confident lines, no fill, negative space as shape, 2pt stroke`

Use container.image_gen. Never generate on white or colored square background.

### 4. Validation loop (must do before delivery)

- [ ] Transparency check: does image have alpha channel, no white box
- [ ] Grayscale check: convert to grayscale, is focal point still clear
- [ ] Small-scale check: would this read at 2 inches / 200px
- [ ] Line weight check: are outlines >=1pt, text tracking not colliding
- [ ] Shape intent check: does border psychology match vibe requested

If any fails, regenerate with amplified contrast, thicker stroke, or simpler composition.

## Output format

Deliver:
- RGBA PNG, transparent background, subject centered, die-cut edge implied
- Suggested shape type and why
- Notes: line weight used, contrast strategy, style applied

If sticker pack: generate 3-6 variations with same style system but different poses/subjects, keep line weight and palette consistent.

## Advanced

For detailed principles, read references/ as needed:
- `references/research.md` - full anatomy distilled from your research doc
- For style specifics: vintage = bendy jointless limbs, pie-cut pupils, smooth flow; cyber-core = sharp geometric, glitch, neon; minimalist = clean lines no fill, negative space active; watercolor = soft blurred edges, visible brush, translucent layers

Do not bundle library code. Keep prompts judgment-driven. Determinism via transparent PNG output, not via prose alone.
