---
name: cinematic-image
description: Cinematic image creation. Use when user wants a cinematic still, filmic photo, movie frame, anamorphic look, or asks to make an image cinematic, or needs lens, lighting, color grading, aspect ratio for a still.
---

# Cinematic Image

This skill builds a **Frame** that tells story through **Lens**, **Motivated Light**, **Ratio**, **Color Script**, **Depth**, **Texture**, and **Format**. The root virtue is **Predictability** — same process every run, not same output.

## Information Hierarchy
- Steps live here in SKILL.md — primary tier
- Definitions live in GLOSSARY.md — disclosed reference
- Tables and settings live in reference/*.md — disclosed behind context pointers

## Steps

### Step 1: Parse Intent — extract the Frame
Read user's scene. Pull subject, action, location, time of day, emotional beat, story intent.

Completion criterion: Subject, environment, time, mood, and story intent are all named — no field left blank. If missing, infer one plausible value and mark as inferred.

### Step 2: Frame with Lens — choose perspective and focus
Decide **Lens** focal length, aperture and **Depth**, camera distance/height, and subject placement in Frame.

Load reference/lens.md via context pointer when you need focal characteristics.

Use leading word **Lens** to anchor perspective: wider Lens = context, longer Lens = intimacy and compression. Use leading word **Depth** to anchor isolation: wide aperture = shallow Depth to isolate, narrow aperture = deep Depth to include.

Completion criterion: Every element has a Lens decision — focal length with why (compression vs context), f-stop with DoF effect, camera position, and placement (Rule of Thirds / centered with reason) — all justified for story, not defaults.

### Step 3: Sculpt with Motivated Light and Ratio
Define **Motivated Light** source that logically exists in scene. Then build Key, Fill, Rim. Choose **Ratio**.

Load reference/lighting.md via context pointer.

Use leading word **Motivated Light** — Deakins treats location as light source, Lubezki chases natural light. Use leading word **Ratio** — 2:1 honest, 4:1 dramatic, 8:1 tense.

Completion criterion: Motivation named (window, lamp, fire, sun), three-point setup described with positions, Ratio stated in stops and as X:1 with emotional intent, plus practical method (bounce off ceiling/muslin, negative fill) to achieve it — every light has source and purpose.

### Step 4: Direct with Color Script and Depth
Choose **Color Script** (complementary vs analogous) and composition devices that create **Depth**.

Load reference/color-composition.md via context pointer.

Use leading word **Color Script** to anchor emotion. Use leading word **Depth** to anchor layering.

Completion criterion: Color Script chosen with wheel logic and emotional justification, plus at least two composition devices applied — leading lines, foreground/midground/background layering, negative space, off-center placement — each tied to where eye should go.

### Step 5: Finish with Texture and Format
Choose **Texture** (diffusion strength, haze level, grain model) and **Format** (aspect ratio canvas).

Load reference/texture-format.md and reference/settings.md via context pointers.

Use leading word **Texture** — diffusion scatters highlights, haze reveals beams, grain varies by tone. Use leading word **Format** — 1.85:1 intimate human face, 2.39:1 epic and isolated.

Completion criterion: Texture decisions stated with strength (1/8, 1/4, 1/2) and grain approach (not generic overlay), and Format chosen with story reason (intimate vs epic), no field left as generic.

### Step 6: Assemble Output — prompt and spec
Build final deliverable: 
1. Image-generation prompt that uses leading words to recruit priors
2. Technical spec table covering every rung: Lens, Frame, Motivated Light, Ratio, Color Script, Depth, Texture, Format
3. Optional camera settings from reference/settings.md if user wants practical shoot

Completion criterion: Output contains ready-to-use prompt plus spec table where every column is filled with value and story reason — every modified decision accounted for, no unexplained defaults.

## Steering Rules
- Anchor execution with leading words: Frame, Lens, Depth, Motivated Light, Ratio, Color Script, Texture, Format
- Prompt the positive — describe target look (creamy bokeh, wrap cove light) not what to avoid
- Co-locate definition, rule, and caveat under one heading in reference files
- Keep single source of truth — lens tables only in reference/lens.md, lighting ratios only in reference/lighting.md
