---
name: make-transparent
description: "Use when the user wants cutout on transparent background — says make transparent, remove background, remove bg, cut out subject, isolate subject, PNG with alpha, transparent logo, sticker, icon, emoji, badge, clip art, game asset. Generates subject on flat key color then chroma-keys to RGBA PNG; retries with binary mask for soft edges. When another skill needs cutout or alpha PNG."
tool_bindings:
  - shell
  - media_subagent
---

# Make Transparent — cutout skill

A skill to wrangle determinism out of image-gen's no-alpha limit. Leading word is **cutout**. Every run follows the same process, not the same output.

For bold terms see GLOSSARY.md — that's the disclosed reference.

## Step 1 — Generate source on flat key

Completion criterion: source image file exists at /mnt/data/* with perfectly flat solid key background, even lighting, no shadows/gradient/vignette/props/floor; hex recorded for Step 2.

- Pick **key color** far from subject hues to avoid eating subject: magenta `#FF00FF` (default), chroma green `#00B140`, chroma blue `#0047BB`, orange `#FF7A00`. Avoid nearest hue — no green for foliage, no blue for sky/denim/water, no magenta/orange for warm/pink/red.
- If request points at existing image (user upload, or earlier generation where user says "make it transparent"), do NOT regenerate. Use that exact file path as source for mask path. For text-to-image, call `container.image_gen` describing subject plus "on a perfectly flat, uniform, solid <name> (<hex>) background: even studio lighting, no shadows, gradient, vignette, props, or floor; the subject itself contains no <name>".
- Save returned file_path as --input for next step.

## Step 2 — Chroma cutout

Completion criterion: `cutout.py chroma` ran via `container.shell`, printed `status=...` line, and output PNG exists at unique --out path.

```bash
python3 scripts/cutout.py chroma \
  --input "/mnt/data/<from Step1>" \
  --bg-color "#FF00FF" \
  --out "/mnt/data/<short>_cutout.png"
```
Quote --bg-color, use unique descriptive --out.

## Step 3 — Check status

Completion criterion: status classified and routed — every modified subject accounted for.

- `ok` → clean cutout, go to Step 5
- `color_edge` → key clung to hair/fur/feather soft edges, go to Step 4
- `suspect_nothing_removed` (kept ~1.0) → wrong --input or --bg-color mismatch, fix and rerun Step 2
- `suspect_all_removed` (kept ~0.0) → key too close to subject, regenerate Step 1 with more distant key

## Step 4 — Mask retry (only on color_edge branch)

Completion criterion: `cutout.py mask` prints `status=ok` and output PNG exists.

- SOURCE: Step 1 output, or user's upload for image-to-image (don't restyle)
- Generate MASK: call `container.image_gen` with SOURCE as image entry. Prompt: same framing/aspect/resolution as input, ENTIRE foreground pure white #FFFFFF fully filled including interior detail, background pure black #000000, silhouette position EXACT as input with no move/crop/rotate/rescale/restyle/recolor/redraw, hard edges only, no gray/anti-aliasing/shadows/text.
- Cut: 

```bash
python3 scripts/cutout.py mask \
  --source "/mnt/data/<source>" \
  --mask "/mnt/data/<mask>" \
  --out "/mnt/data/<short>_cutout.png"
```

If `suspect_nothing_removed` → wrong mask or need --invert. If `suspect_all_removed` → --invert or regenerate mask.

## Step 5 — Deliver

Completion criterion: final reply contains one short sentence plus inline RGBA PNG using exact --out path: `![transparent image](container:///mnt/data/<out>.png)` — every branch reaches this.

Reference: external reference is `scripts/cutout.py`. Do not re-implement chroma/mask inline.
