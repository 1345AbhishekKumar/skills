---
name: ultra-clean-fashion-photo
description: Ultra-clean atelier photography — use when user wants ultra-clean 8K photorealistic fashion image, quiet luxury studio editorial, premium seamless backdrop full-body shot, atelier-clean garment rendering, DSLR not illustration/3D/anime.
---

# Ultra-Clean Fashion Photo

Leading word: **ultra-clean** = 8K photorealistic DSLR, seamless neutral studio, softbox-controlled light, full-frame garment readability, liquid drape, calm dignified mood. Think atelier, not anime.

This skill is model-invoked. It fires when the shared language `ultra-clean`, `quiet luxury`, `atelier`, `clean studio editorial`, `8K fashion photo` appears.

## Steps

### 1. Extract atelier slots
Parse user request into slots: garment_type, silhouette, textile, palette, framing, mood.
- Do legwork: read any attached reference images, scan conversation for prior palette.

**Completion criterion:** Every slot filled or explicitly marked missing. No guessing. Every modified garment mentioned is accounted for.

### 2. Compose from canonical template
Build prompt from TEMPLATE.md — do not rewrite template sentences. Fill slots into the 7 mandatory blocks in order.

Mandatory blocks:
1. Photorealism guard
2. Studio environment
3. Framing
4. Subject
5. Styling
6. Textile
7. Lighting/mood + 8K

**Completion criterion:** Final prompt string contains all 7 blocks verbatim in order, contains `shoes visible, figure fills most of frame height`, contains `Photorealistic DSLR photograph, NOT illustration, NOT 3D render, NOT anime`, contains `8K, ultra detailed, ultra clean`, and contains zero forbidden tokens from GLOSSARY.md blacklist.

### 3. Generate ultra-clean
Call container.image_gen with conversation = [{text: final_prompt}], output_dir=/mnt/data/gallery/.

**Completion criterion:** image_gen called exactly once per requested variation, with snapshot_id reused for variations to keep same model face.

### 4. Verify atelier bar
Check image: seamless backdrop present, premium floor visible, head-to-toe, shoes visible, liquid drape, not illustration.

**Completion criterion:** Every checklist item passes or regeneration is triggered with sharper positive prompt.

## Reference (in-skill)

### Positive phrasing, not negation
State what to do: `photorealistic DSLR photograph`, `clean high end fashion photography studio`, `soft premium lighting`. Keep `NOT illustration, NOT 3D render, NOT anime` only as hard guardrail paired with positive, not as steering.

### Branching
- Branch A: full-body editorial (default) — requires shoes visible, figure fills height
- Branch B: textile detail — requires macro drape, surface sheen, same palette but cropped
Inline what both branches need (photorealism guard, studio, lighting). Disclose branch-specific framing behind pointer: see TEMPLATE.md#branches

## Context Pointers
- For canonical wording, see TEMPLATE.md
- For leading word definitions and blacklist, see GLOSSARY.md
