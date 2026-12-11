# GENERATOR_MAP.md — Translation for id-card style — REALISM LOCKED

## Universal Rules
- Aspect ratio: 3:4 or 4:5 vertical
- No stylize. No illustration. Keep photographic.
- REALISM LOCK: Always include `ultra realistic, photorealistic, real person, real skin texture, visible pores, RAW photo, DSLR` in positive. Always include `illustration, cartoon, anime, 3d render, cgi, plastic skin, airbrushed, fake` in negative where supported.

## Midjourney v6 / v7
Prompt + params:
```
[UNIVERSAL MASTER PROMPT], ultra realistic, photorealistic, real person, real skin texture with visible pores and peach fuzz, subtle imperfections, not airbrushed --ar 3:4 --style raw --v 6.0 --q 2 --s 50
```
For v7 use `--v 7 --style raw`
Keep stylize low (50-100) to preserve id-card honesty. Add `--no illustration, cartoon, anime, cgi, plastic skin`

## Flux / Flux Pro / Flux Schnell
Flux loves natural language. Use full sentence, no tags. Flux is best for realism.
```
RAW DSLR photo, ultra realistic photorealistic image of [SUBJECT], [TOP], upper body portrait head to chest, straight frontal view, eye-level, centered, model ID card composition, pure clean white seamless background, soft even studio lighting, minimal shadow, ultra realistic real human, real skin texture with visible pores, fine peach fuzz, subtle skin imperfections, freckles preserved, not airbrushed, not plastic skin, dewy skin, sharp focus, 4k, 8k, shot on Phase One XF IQ4 150MP 80mm lens f/8
```
Settings: guidance 3.5-4.5, no negative needed, sharpness high, realism boost on.

## SDXL / A1111 / ComfyUI / Leonardo
Positive:
```
[SUBJECT], wearing [TOP], upper body portrait, head to chest framing, straight frontal view, model ID card composition, pure clean white background, seamless, soft studio lighting, ultra realistic, photorealistic, hyperrealistic skin, real person, real human, RAW photo, DSLR photo, natural skin texture with visible pores, fine peach fuzz, subtle imperfections, natural freckles preserved, dewy skin, sharp focus, 4k, 8k, shot on Phase One XF IQ4 150MP
```
Negative:
```
busy background, shadow, vignette, dark background, blurry, low res, deformed, illustration, cartoon, anime, painting, 3d render, cgi, fake face, plastic skin, airbrushed skin, over-smoothed skin, beauty filter, face-tuned, doll, mannequin, artificial, heavy makeup, contouring, lipstick smear, over-edited skin, text, watermark, logo, grainy, noisy, duplicate, extra limbs
```
Steps 30-40, CFG 5-7, sampler DPM++ 2M Karras. Use RealVisXL or JuggernautXL for max realism.

## Firefly / Ideogram / DALL·E 3
Use Universal Master Prompt verbatim. Add:
`studio photo, white backdrop, casting photo, model comp card, ultra clean, high detail`

For DALL·E 3, prepend: `A photorealistic studio portrait photo of...`

## Resolution Boosters
Always add: `shot on Phase One XF IQ4 150MP, 80mm lens, f/8` — forces 4k/8k detail without changing style.

## What breaks id-card (avoid)
- `fashion editorial, vogue, dramatic lighting, rim light, bokeh, depth of field, cinematic`
- Any color background, any prop, any tilt, any angle other than frontal
