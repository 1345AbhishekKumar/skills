---
name: image-to-motion
description: motion — use when user wants to turn any image into a video prompt, asks for image-to-video, cinematic camera moves, viral hooks and loops, minimalist brand motion, music-reactive visuals, or needs Runway/Pika/Kaiber/SVD prompt engineering
---

A skill that wrangles **predictability** from image-to-video prompting. Every run takes the same process, not the same output.

**Leading words:** motion, hook, depth, parallax, temporal
Repeat them — they anchor execution and invocation.

## Steps

### 1. Ingest the image — extract motion affordances
Read the image relentlessly. List every visual layer: foreground subject, midground action, background texture, light source, implied depth, negative space, texture that can morph.

Completion criterion — Done when you have:
- Resolution + aspect ratio of source
- 3+ layers tagged (foreground/midground/background)
- Light direction + mood words
- One sentence: what in this image *wants* to move

### 2. Define motion goal — lock style and payoff
Ask or infer payoff. One branch per goal:

- **cinematic:** drama, realism, depth
- **minimalist:** calm, brand, product, negative space
- **viral:** hook, loop, transformation, energy
- **artistic:** music, abstract, style transfer

Completion criterion — Done when style branch is named, duration (2-10s per clip) and platform (9:16 TikTok, 16:9 film, 1:1 feed) are explicit.

If style is ambiguous, default to cinematic and state it.

### 3. Select tool — match payoff to engine
Use pointer: when you need pricing, credits, and control comparison, load `REFERENCE-TOOLS.md`.

Decision rule:
- cinematic depth + camera control -> Runway Gen-4.5
- viral velocity + fast iteration + UGC -> Pika 2.2+ / Pikaffects / Pikaframes
- audio-driven + stylized -> Kaiber
- open-source / custom pipeline -> Stable Video Diffusion

Completion criterion — Done when tool name + why + credit cost per clip is stated.

### 4. Draft motion prompt — camera + scene + action + style
Use the universal formula:

`[Camera Movement] + [Scene Description] + [Subject Action] + [Style Details]`

Runway variant: `The camera [motion] as the subject [action]. [Optional extra details]`

Rules:
- Start with camera. One primary camera move per prompt.
- Use positive, active language: "smooth stable drift" not "no shake"
- Describe parallax explicitly: foreground moves faster than background
- For full lexicon of moves, load `REFERENCE-CAMERA.md`
- For style recipes and examples, load `REFERENCE-STYLES.md`

Completion criterion — Done when you have:
- 1 master prompt following formula (under 40 words)
- 2 variant prompts for same image (different camera or action)
- Motion intensity tagged (subtle / moderate / dynamic)

### 5. Add negatives and tech spec — enforce temporal cleanliness
Temporal consistency is non-negotiable.

Add:
- Negative prompts: watermark, text, clutter, morphing, flicker, extra limbs
- Tech: aspect ratio, resolution (1080x1920 for vertical), fps (24 cinematic, 30 minimalist, 30-60 viral), codec H.264 mp4, bitrate 10-15 Mbps, file <500MB TikTok
- Safe zone note for text overlays: keep critical text out of top 120px and bottom 120px in 9:16

Completion criterion — Done when prompt pack includes master + variants + negatives + tech block.

### 6. Chain and export — plan payoff
If target >10s, plan sequential prompting: generate clip, use last frame as next input. Or Pikaframes: define up to 5 keyframes.

Provide checklist from `REFERENCE-CHECKLIST.md` filtered to selected branch.

Completion criterion — Done when user receives copy-paste ready prompt pack + tool recommendation + export settings + chain plan if needed. Every modified layer from Step 1 accounted for in motion.

## In-skill Reference (needed by every branch)

### Prompt Pack Template
```
TOOL: [Runway Gen-4.5 / Pika 2.2 / Kaiber / SVD]
STYLE: [cinematic / minimalist / viral / artistic]
DURATION: [4s / 5s / etc]
CAMERA: [one move]

MASTER:
"[Camera move] through [scene], [subject action], [lighting + mood], [style tags]"

VARIANT A (different camera):
"[Camera]..."

VARIANT B (different action):
"[Camera]..."

NEGATIVE: "no watermark, no text, no clutter, no flicker, no morphing, no extra people"

TECH: 1080x1920 9:16, 24fps, H.264, 12 Mbps

CHAIN: [last-frame -> next prompt if needed]
```

### Co-location rule
Keep camera definition, when to use it, and failure mode together in `REFERENCE-CAMERA.md`. Do not scatter.

## External References — Progressive Disclosure

- When you need full camera moves, depth techniques, and Motion Brush / Director Mode phrasing, load `REFERENCE-CAMERA.md`
- When you need style-specific recipes, mood lexicon, and hook formulas, load `REFERENCE-STYLES.md`
- When you need pricing, credits, resolution costs, and model comparison, load `REFERENCE-TOOLS.md`
- When you need pre-generation, generation, and post-production checks, load `REFERENCE-CHECKLIST.md`

Pointer wording is intentional — load only when condition matches.

## Pruning notes for maintainers
- Single source of truth: camera definitions live only in CAMERA.md, tool pricing only in TOOLS.md
- No-op test: "be creative" fails — replace with checkable "produce 1 master + 2 variants under 40 words each"
- Negation: state positive target ("smooth stable motion") not ban ("don't shake"). Keep negatives only in Negative block where platform requires it.
