---
name: cinematic-hope-japanese
description: Use when user wants cinematic fine art hope portraits, quiet hope posture photographs, Japanese logotype variations, different poses places styles, 4:5 vertical cinematic realism images.
---

# Cinematic Hope Japanese — predictable image set generator

Leading words: **hope-posture**, **japanese-logotype**, **cinematic-portrait**. Repeat them verbatim; they anchor execution and invocation.

## Purpose
Generate 5-6 distinct cinematic fine art photographs expressing quiet hope through body language, each with a unique Japanese logotype, pose, place, and style, and archive assets.

## Steps

### Step 1 — Parse Intent
Extract:
- count (default 6 if user says 5 to 6)
- face mix (back-only vs mixed face-visible + sitting)
- pose diversity requirement
- logotype uniqueness requirement

Completion: intent parsed into count, face-mix, and diversity flags.

### Step 2 — Assign Unique Slots
For each of N images, assign one unique from each catalog:
- one pose branch from references/pose-place-style-catalog.md (no repeats)
- one place branch (no repeats)
- one style branch (no repeats)
- one kanji from references/logotype-catalog.md (no repeats)

If count >6, pull from extended logotype set.

Completion: every slot filled, zero duplicates across pose/place/style/kanji.

### Step 3 — Build Prompts with Template
Use references/prompt-template.md. Insert assigned slots. Keep hope-posture definition intact. Keep cinematic-portrait camera and light intact. Ensure japanese-logotype placement varies (bottom right, top left, bottom center, middle left, lower center, upper right).

Completion: N prompts built, each contains hope-posture, cinematic-portrait, and unique japanese-logotype.

### Step 4 — Generate Images
Call image_gen once per prompt in parallel, 4:5 vertical, /mnt/data/gallery/. Use strict face rule: if pose is standing-back, add "face completely hidden no face visible". Otherwise "face visible".

Completion: N images generated, file_paths returned.

### Step 5 — Archive Assets
Copy each generated image into assets/ folder with descriptive name. Keep existing assets; do not delete. Verify assets folder contains at least N new files.

Completion: assets folder contains N newly archived images, paths verifiable.

### Step 6 — Present Gallery
Embed each image with its kanji meaning, pose and place. 1-2 sentences acknowledging set, ending with short question about refining.

Completion: gallery rendered, all images embedded, question asked, follow_up_suggestions widget will be added by caller.

## Reference — In-skill

- Completion criteria above are checkable: count duplicates, file existence.
- Modest clothing always: full coverage linen dresses, shirts + pants, cardigans.
- Light: soft neutral overcast daylight only.
- No symbolic objects, no dramatic rays, no glowing horizon.

## External References

- Logotypes: see references/logotype-catalog.md — use via context pointer when assigning kanji.
- Pose/Place/Style: see references/pose-place-style-catalog.md — use via context pointer when assigning diversity.
- Template: see references/prompt-template.md — use via context pointer when building prompts.

## Failure Modes to Avoid

- Premature completion: do not present gallery before assets archived.
- Duplication: same kanji or same pose twice in one set — violates uniqueness.
- Sediment: do not add new meanings to this skill file; put new catalogs in references/.
- Negation: do not write "don't show face" — write positive face_rule.
