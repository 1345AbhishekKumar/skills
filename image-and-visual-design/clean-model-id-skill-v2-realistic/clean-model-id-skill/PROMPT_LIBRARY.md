# PROMPT_LIBRARY.md — Templates for id-card

## Universal Master Prompt (generator-agnostic)
```
[SUBJECT VARIABLES], wearing [TOP], upper body portrait, head to chest framing, straight frontal view, eye-level, centered, model ID card composition, casting polaroid, pure clean white background, seamless background, soft even studio lighting, softbox, minimal shadow, true color, neutral pose, facing camera directly, ultra realistic, photorealistic, hyperrealistic, real person, real skin texture, natural skin with visible pores, fine peach fuzz, subtle skin imperfections, freckles preserved, not airbrushed, not plastic, RAW photo, DSLR photo, sharp focus, ultra clean, minimal, dewy skin, 4k, 8k, shot on Phase One XF IQ4 150MP 80mm lens f/8
```

## Subject Presets (from your examples)

### 1. Western Blonde (your Midjourney original)
`western female fashion model, long light blonde hair, sleek and straight, middle part, light blue or green eyes, wearing a simple fitted white sleeveless tank top`

### 2. East Asian Straight Black (Image 1)
`east asian female fashion model, long straight black hair, sleek, middle part, light grey-blue eyes, freckles across nose and cheeks, wearing simple fitted heather light grey long sleeve raglan top with white contrast stitching`

### 3. East Asian Wavy Black (Image 2)
`east asian female fashion model, long wavy dark brown to black hair, middle part, soft waves, dark brown eyes, subtle freckles, dewy skin, wearing sheer vintage floral blouse with ruffled collar`

### 4. Albino / Ultra Pale (Image 3)
`western female fashion model, very long straight platinum blonde hair, sleek and wet look, middle part, light blue eyes, ultra pale skin, pink glossy lips, wearing simple fitted white ribbed sleeveless tank top`

### 5. East Asian Short Bob Wet (Image 4)
`east asian female fashion model, short to shoulder length straight black hair, wet look, middle part, light grey-blue eyes, dense freckles, wearing simple fitted heather grey short sleeve mock neck top with lace trim`

Add `neutral expression, mouth closed, direct eye contact` to all.

## Clean Tokens to always append — REALISM LOCK
`ultra realistic, photorealistic, hyperrealistic skin, real person, real human, natural skin texture with visible pores, fine peach fuzz, subtle imperfections, freckles preserved, not airbrushed, not plastic skin, RAW photo, DSLR, ultra clean background, pure white backdrop, high resolution, 4k, 8k, ultra detailed, sharp focus, shot on Phase One XF IQ4 150MP, 80mm lens f/8`

Anti-realism negatives to add where generator supports it:
`illustration, cartoon, anime, painting, 3d render, cgi, fake face, plastic skin, airbrushed skin, over-smoothed, beauty filter, face-tuned, doll, mannequin, artificial`
