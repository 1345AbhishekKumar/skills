---
name: clean-model-id
description: "id-card portraits — Use when user wants clean model ID card portraits, ultra-clean white background casting photos, model polaroid style headshots, head-to-chest frontal portraits, or to convert a Midjourney ID prompt to Flux, SDXL, or other generators."
---

# clean-model-id — Ultra-Clean Model ID Card

This skill produces **id-card** style portraits. Predictability comes from locking composition and cleanliness, varying only subject variables.

## Steps

### Step 1: Parse subject into variables
Extract from user request:
- ethnicity / gender presentation
- hair: length, color, texture (sleek/straight/wavy), part (middle/side), finish (wet/dry)
- eyes: color, shape
- skin: tone, details (freckles, dewy)
- top: color, cut, sleeve, neckline, fabric
- mood: neutral, soft, intense

Completion criterion: Every variable has a value — either user-supplied or defaulted to `western female, long light blonde hair sleek straight middle part, light blue-green eyes, simple fitted white sleeveless tank top, neutral expression`. No variable left ambiguous.

### Step 2: Build locked id-card base
Compose using this exact order: SUBJECT + TOP + FRAMING + BACKGROUND + LIGHTING. Do not invent new framing.

Use:
- Framing: `upper body portrait, head to chest framing, straight frontal view, eye-level, centered, model ID card composition`
- Background: `pure clean white background, seamless, no shadow, no prop`
- Lighting: `soft even studio lighting, softbox, minimal shadow, true color`
- Pose: `facing camera directly, shoulders relaxed, neutral pose`

Completion criterion: Base prompt contains all 4 locked blocks (framing, background, lighting, pose) verbatim.

### Step 3: Apply ultra-clean + hyper-realism layer
Add cleanliness, resolution, and realism modifiers from reference. This is what stops AI-plastic look.

Required tokens — realism locked:
`ultra realistic, photorealistic, hyperrealistic skin, real person, real skin texture, natural skin with visible pores, fine peach fuzz, subtle skin imperfections, freckles preserved, not airbrushed, not plastic, RAW photo, DSLR photo, shot on Phase One XF IQ4 150MP + 80mm lens f/8, sharp focus, ultra clean, minimal, dewy skin, 4k, 8k`

Forbidden in this step: illustration, cartoon, 3d render, cgi, anime, painting, over-smoothed, beauty filter, face-tuned.

Completion criterion: Final prompt includes ALL realism tokens (ultra realistic + photorealistic + real skin texture + visible pores + RAW photo + DSLR) and contains no forbidden terms. No heavy makeup, no filter, no stylization.

### Step 4: Adapt to target generator
Translate base + clean layer to requested generator syntax. See `GENERATOR_MAP.md` via pointer.

If user does not name generator, output universal prompt + Flux and SDXL versions.

Completion criterion: Output contains final prompt(s) for requested generator(s) with correct parameters, negative prompt where needed, and aspect ratio 3:4 or 4:5. Every requested generator has a prompt.

## Reference

### Core DNA (what every branch needs)
This style is not fashion editorial. It is casting.

- **id-card**: tight, honest, unretouched-looking but ultra high-res. Model sits 1.5m from white seamless.
- Skin: natural texture, freckles preserved, no airbrushing
- Makeup: minimal to none, glossy lips allowed, no heavy contour
- Hair: neat but not overstyled
- Clothing: simple, fitted, solid colors — white, heather grey, ribbed tank, short-sleeve tee
- Expression: neutral, mouth closed, direct eye contact

### Variable Slots
Use exact phrasing: `[ethnicity] female fashion model, [hair length] [hair color] hair, [hair texture], [part], [eye color] eyes, wearing [top description]`

Example: `eastern asian female fashion model, long straight black hair, middle part, light blue eyes, wearing simple fitted heather grey long sleeve raglan top`

### Progressive Disclosure
- For full prompt templates per subject type, see `PROMPT_LIBRARY.md`
- For generator syntax, parameters, and negatives, see `GENERATOR_MAP.md`
