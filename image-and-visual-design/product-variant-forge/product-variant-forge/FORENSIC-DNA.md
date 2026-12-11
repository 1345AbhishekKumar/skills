# Forensic DNA — Disclosure for Product Variant Forge
# Source: 10 reference images forensic analysis

This is the shared style lock from your references. This file is the single source of truth for lighting, color, background, camera.

## Lighting DNA
- Large soft diffused natural window key, camera left, high fill ratio
- Very soft shadows, no hard specular on fabric
- For product close-ups: single soft side key with long soft shadow to right
- Exception: graphic window shape allowed on wall/floor for minimal mood, but keep subject soft

## Color Grade DNA
- Warm greige base: beige, oatmeal, cream, off-white, charcoal, olive, pale sky blue
- Desaturated, low saturation, lifted blacks, matte low-contrast finish
- Light grain, texture-first sharpening, no over-smoothing
- No saturated primaries, no neon

## Background DNA
- Light off-white seamless wall
- Floor: sand or short grass with small rock prop + dried pampas / dried grasses cluster left/right
- Props: small blue-gray rock, dried yellow flowers, leafy green patch (sparse, never busy)
- Never busy urban, neon, graffiti unless user explicitly overrides

## Camera DNA
- Lens: 50-85mm natural, 85-100mm for macro detail
- Angle: eye-level, straight-on or slight 3/4, centered full-body or tight shoulder/foot crop
- DOF: medium for full-body (subject sharp, background slightly soft), shallow for detail (toe separation, embroidery sharp)
- No wide-angle distortion, no Dutch tilt

## Composition DNA
- Centered subject, negative space on top
- Props used for depth, not distraction
- Calm, still, introspective mood

## Product Preservation Rule
- Identity tokens = colorway + material + cut + distinct detail (e.g., bouclé texture, five-toe separation, quilted plaid)
- Repeat verbatim in every variant prompt
- Never add logos/text unless product has them
- Preserve texture: canvas weave, sheer drape, leather grain, fuzzy pile

## Flex Override Rule
- If user asks for flex/stunt/jump, KEEP Lighting/Color/Background/Camera DNA intact
- Only change pose/action/energy, not grade or set
- Example: boy wearing sneaker doing stunt → same sand + pampas background, same soft light, same matte grade, but pose = mid-air kick
