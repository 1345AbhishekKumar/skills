---
name: studio-photoshoot
description: Use when user wants to create polished studio photoshoot-like images, commercial product shots, e-commerce white background, portraits, fashion lookbooks, or cinematic gel and haze looks. Also use when user asks for studio lighting setups, backdrop selection, camera settings for studio, posing guidance, or post-production polish workflow.
---

# studio-photoshoot — Polished Commercial Studio Images

A skill that wrangles polish — commercial-grade studio images from a single repeatable process. Leading words: sculpt, wrap, separation, clean, direct, pop. See reference/GLOSSARY.md.

## Steps

### Step 1: Clarify intent — pin purpose
Determine purpose before touching light.

Ask or infer:
- Purpose: `product` | `portrait` | `fashion` | `cinematic`
- Subject: what it is, material, skin tone if portrait
- Mood: 1-2 words (clean, dramatic, soft, high-contrast, ethereal)
- Usage: e-commerce white, corporate headshot, lookbook story, portfolio

**Completion criterion:** Purpose is one of the four, subject described in one sentence, mood is 1-2 tokens, usage is stated. Do not proceed without these four.

### Step 2: Sculpt light — one job per light
Choose light count by purpose. Use leading word SCULPT.

- Product starting point: 1 light at 45° camera-left/right, 1ft above subject, diffused. White polyboard opposite as fill.
- Portrait starting point: 1 large modifier (octabox 150cm or softbox 3x4ft) centered, then expand.
- Professional portrait/fashion: 3-point — Key (tone), Fill (detail), Rim (separation).

For each light define: position, modifier, power ratio, job.

- Key: sets direction and character
- Fill: 1-2 stops under key for portrait, reveals shadow detail without flattening
- Rim/Back: 45° behind subject, creates separation lift

Modifier choice: See reference/LIGHTING.md. Add grid to control spill, snoot for focused pool.

**Completion criterion:** Every active light has position, modifier, and job written. Fill ratio is explicit or explicitly omitted for contrast. Rim is present or its absence is justified as flat-look intent.

### Step 3: Stage foundation — background and camera
Background and camera are the bedrock of polish. Use leading word CLEAN.

- Background:
  - product / e-commerce / headshot: seamless paper white, matte, lit separately if infinite white needed
  - editorial / fashion: muslin, canvas, textured drop; light it to preserve gradation
  - Note: paper absorbs ~10-15% more light than vinyl; boost background light accordingly

- Camera language — defaults for studio:
  - ISO 100 for max dynamic range, zero grain
  - Aperture: f/8-f/11 product for deep depth and lens sweet spot, f/2.8 portrait for shallow bokeh and isolation, f/8 portrait when full face sharpness needed
  - Shutter: 1/125-1/200s at or below flash sync to avoid banding
  - Lens: macro/standard prime product, 85mm telephoto portrait
  - File: RAW, tripod locked

See reference/CAMERA.md for full table.

**Completion criterion:** Backdrop material, color, and whether it has its own light is stated. Camera settings list ISO, aperture with reason, shutter at/below sync, lens, RAW.

### Step 4: Style and pose — purpose-driven curation
Styling communicates purpose. Use leading word DIRECT.

- E-commerce product: clean simple wardrobe, no busy pattern, minimal functional props, utilitarian angles that show construction
- Fashion/lookbook: wardrobe + hair + makeup build one story, pose choreographs personality
- Portfolio: consistent aesthetic across set

Pose — studio flattering baseline:
- Body 30-45° off camera, weight shifted
- Chin forward, slight down tilt to define jawline
- Shoulders dropped to release tension
- Create space between arms and torso for shape
- Clear cues: "lift chin", "relax shoulders", "push chin forward"

Avoid square-on straight, arms pressed flat.

**Completion criterion:** Wardrobe/prop choice tied to purpose in one sentence. Pose includes body angle, chin, shoulders, and arm space.

### Step 5: Polish pass — systematic post
RAW is starting point. Polish is frequency + color + background.

- Cull selects first
- Retouch: frequency separation for portrait (texture vs tone), clone/heal for product dust/scratches. Preserve skin texture, avoid plastic smoothing.
- Color: tethered + color checker reference, white balance to ~5500K studio, order: white balance/tint → exposure/contrast → creative grade. Monthly monitor calibration.
- Background cleanup: clone/heal wrinkles/dust or AI wrinkle tool for paper, Background Eraser / Select Subject for non-white isolation

See reference/POST.md for checklist.

**Completion criterion:** Checklist has retouch method, color order, and background cleanup method specified.

### Step 6: Compose final — render prompt or shoot plan
Translate all decisions into one image_gen prompt or physical shoot plan.

Template:
> [purpose] studio shoot, [subject], [mood], Key: [modifier] at [position] [power], Fill: [modifier/ratio or polyboard], Rim: [modifier/position] for separation, Background: [material color lit with X], Camera: ISO 100, [aperture] [shutter] [lens] RAW tripod, Styling: [wardrobe], Pose: [angle cues], Polish: frequency separation skin, calibrated color ~5500K, clean seamless background, [wrap/separation/pop cues]

Add reference/CHEATSHEETS.md shortcut when user wants budget, classic, or cinematic quickly.

**Completion criterion:** Final prompt/plan contains light with jobs, background with light, camera with ISO/aperture/shutter/lens/RAW, styling, pose, polish cues. Ready for image_gen or execution. Every modified element from Steps 1-5 accounted for.

## Reference — in-file, secondary tier

### Leading words in this skill
- **sculpt:** light paints form with intentional direction
- **wrap:** large modifier quality that envelops contours
- **separation:** rim light lift off background, depth
- **clean:** minimal distraction, matte seamless, noise-free base ISO
- **direct:** clear simple pose cues that relax subject
- **pop:** gel/haze color that separates without washing subject

### Anti-sprawl rule
Top holds only what every branch needs. Branch-specific tables live behind pointers: reference/LIGHTING.md, reference/CAMERA.md, reference/POST.md, reference/CHEATSHEETS.md, reference/GLOSSARY.md.
