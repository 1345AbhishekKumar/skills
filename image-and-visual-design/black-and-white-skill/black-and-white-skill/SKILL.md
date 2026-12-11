---
name: black-and-white-skill
description: "monochrome creation — Use when user wants black and white image, make image black and white, convert to monochrome, desaturate photo, turn color to grayscale, create black and white portrait, landscape in black and white, emulate daguerreotype, calotype, gelatin silver print, platinum palladium, selenium gold sepia toning, apply Zone System, pre-visualize zones, control tonal range, enhance form texture light shadow, mentions monochrome, grayscale, bw, zone, luminance, D-max, fiber-based, resin-coated, inkjet"
---

# monochrome — deliberate reduction to light, shadow, form

Leading words: monochrome, luminance, zone, form, texture. Every step ends on a checkable completion. Full definitions in GLOSSARY.md. Historical processes, digital methods, print media in REFERENCE.md.

## When to fire
Fires on two branches. Keep branch detection tight.

- Branch A — Generate: user describes a new image and wants it black and white. No source image.
- Branch B — Convert: user provides an image and wants it rendered black and white, with optional emulation or toning.

Completion: branch classified, and for Convert, source image path recorded.

## Steps

### Step 1 — Classify intent and material
Read prompt and image presence. Decide Generate vs Convert. For Convert, note if user wants specific ancestry: daguerreotype, calotype, gelatin silver, chromogenic, platinum-palladium, pigment inkjet, or modern toning selenium/gold/sepia.

Completion: intent = Generate or Convert, ancestry = none or one of [daguerreotype, calotype, gelatin-silver, chromogenic, platinum-palladium, pigment-inkjet, selenium, gold, sepia, tri-x, orthochromatic], and source file list complete.

### Step 2 — Pre-visualize zones
Apply Zone System. Assign key subjects to zones 0-X.

- Zone 0 pure black no detail, Zone X pure white no detail, Zone V middle gray
- Map: skin, sky, foliage, shadow texture, highlight detail to target zones
- Decide what to preserve vs sacrifice

Example map: subject skin -> Zone VI, shadow with texture -> Zone III, sky -> Zone VII

Completion: zone map written as list of subject -> zone, with at least one shadow and one highlight assignment.

### Step 3 — Choose luminance philosophy
Select conversion logic based on intent and zone map. This is where reduction becomes expression.

- luminosity: single weight per pixel, formula brightness = 0.2*r + 0.7*g + 0.1*b, fast global translation, no color differentiation
- channel-mixing: control red/green/blue contribution to gray, virtual filter pack, darken sky via blue suppression, lighten/darken foliage via red weight, use when tonal separation of same brightness colors needed
- curve-emulation: reshape tonal response to mimic film stock D-logE curve, gentle S for fine-grain orthochromatic, steep contrast for Tri-X, controls toe and shoulder, highlight roll-off, latitude

Completion: one method chosen with parameters documented (channel weights or curve shape or film stock).

### Step 4 — Execute monochrome
- For Generate: forward prompt to image_gen, prepend monochrome constraints from Steps 2-3. Always specify black and white photograph, no color, film grain, light quality, zone placement.
  Example: "black and white photograph, gelatin silver print, Zone VI skin, deep Zone III shadows with texture, soft highlight roll-off"
- For Convert: forward source image and method. Use conversation array with text describing target luminance and ancestry. Do not add color terms. If emulation requested, add material cues: mirror-like daguerreotype, paper fiber calotype, velvety fiber-based, embedded platinum matte.

Completion: image output exists, monochrome palette confirmed, no unintended color cast unless toning requested.

### Step 5 — Evaluate form and materiality
Check image against zone map. Verify D-max depth, texture emphasis, form clarity, figure-ground separation.

- If ancestry requested, verify characteristic: daguerreotype angle-dependent reflectivity, calotype softness, gelatin-silver sharpness, platinum wide midtone separation
- If toning requested: selenium warmer blacks increased D-max, gold cooler bluer blacks, sepia warm brown
- If print medium mentioned: fiber-based rich three-dimensional, resin-coated fast glossy, platinum embedded matte, inkjet high D-max

Adjust via follow-up generation with refined zone or channel weights.

Completion: evaluation notes D-max, texture, form match to pre-visualization, and toning/paper choice justified.

## Reference — in-skill, used every branch

Monochrome power comes from absence. Stripping color forces engagement with luminance, shadow, form, texture, composition. Color imposes cognitive load; monochrome amplifies emotional resonance, timelessness, graphic structure.

Do not use color adjectives in execution prompts. Use luminance, shadow, highlight, texture, grain, contrast, D-max.

## Pointers — disclose what only some branches need

- Historical processes table and image formation mechanisms -> REFERENCE.md#processes
- Digital darkroom formulas and channel-mixing philosophy -> REFERENCE.md#digital
- Zone System 0-X scale and development control -> REFERENCE.md#zone
- Aesthetic psychology and Gestalt effects -> REFERENCE.md#aesthetics
- Print media surface, archival, workflow -> REFERENCE.md#print

All bold terms defined in GLOSSARY.md
