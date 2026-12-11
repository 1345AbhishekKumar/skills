---
name: passport-photo-maker
description: compliant passport photo maker from portrait upload. Use when user wants passport size photo, uploads image for passport/visa/ID photo, mentions 2x2 inch, 35x45mm, 50x70mm, biometric crop, white background conversion, or asks for printable 4x6 sheet of passport photos. Use when another skill needs country-specific photo specs.
---

# Passport Photo Maker — compliant

This skill exists to wrangle determinism out of a stochastic image model. Root virtue is Predictability — same compliant process every run.

Bold terms are defined in GLOSSARY.md. Country specs are in SPECS.md.

## Steps — primary tier

### Step 1 — Resolve target spec

Read user intent and resolve one authoritative spec before any image work.

Actions:
- Identify issuing country and document (passport, visa, OCI, etc). Default to India 51x51mm white if not stated.
- Load exact dimensions, background color, head height, eye line, DPI, file format from SPECS.md.

Completion criterion: country, dimensions in mm and px at 600 DPI, background RGB target, head height range mm, eye position range mm all recorded. Agent can state them back without guessing.

### Step 2 — Validate source

Perform biometric validation on the uploaded source.

Actions:
- Check face forward: yaw <=10°, pitch <=10°, roll <=5°. Both eyes open, mouth closed, neutral expression.
- Check lighting: no harsh shadow on face or background, no red-eye, no overexposure.
- Check accessories: flag glasses, headphones, head covering, hair over eyebrows/ears.
- Check distance artifact: if background shadow visible, flag distance <0.5m.

Completion criterion: every validation rule in GLOSSARY.md applied, with pass or flagged issue listed. No silent skipping.

### Step 3 — Build compliant crop

This is the tight loop. Build the compliant image with biometric precision.

Actions:
- Replace background with plain uniform target from spec. For US/India: plain white RGB >=240 all channels. For UK/EU: light grey or cream. No texture, gradient, shadow.
- Place head to occupy 70-80% of frame height. Enforce country head height.
- Place eye line at spec height (US: 56-69% from bottom, UK/EU: bottom of eye socket 30-36mm from bottom).
- Crop to exact physical size with 1:1 or 35x45 aspect per spec, no Fit-to-Page scaling. Preserve sRGB color space, keep natural skin texture with unaltered likeness.
- Resize to 600 DPI preferred (minimum 300 DPI). Export pixel dimensions per SPECS.md.

Leading word anchor: repeat `compliant` to recruit biometric priors — every edit must keep the result compliant.

Completion criterion: output file meets all four checks: dimensions exact within ±2mm tolerance, head height within spec range, background uniform and RGB in target range, eye line within spec range.

### Step 4 — Export variants

Produce delivery artifacts with preserved scale.

Actions:
- Export single compliant file as JPEG and PNG in sRGB, file size within portal limit.
- Generate 4x6 inch sheet layout with 2-8 copies, spaced with cut guides, labeled "Print at Actual Size 100%, no borderless".
- Provide compliance summary.

Completion criterion: single file plus printable sheet both present, both labeled with dimensions, DPI, and print instruction "Actual Size 100%".

## In-skill reference — secondary tier

### Background
Definition, rule, caveat co-located: plain means no pattern, no gradient, no shadow; uniform means same RGB across entire background; light must wrap to eliminate umbra by keeping subject 0.5m from wall.

### Head ratio and eye line
Head measured chin to crown. Ratio 70-80% of frame. Eye line measured from bottom edge. Use biometric overlay: blue oval for head, arch for shoulders.

### Likeness integrity
Preserve natural texture, keep unaltered likeness. Allowed: crop, resize, rotate, brightness/contrast correction, background replacement. Produce unfiltered, un-smoothed, un-reshaped result.

## Context pointers — disclosure

- Must-have specs for Step 1: read SPECS.md
- Definitions for Step 2-3: read GLOSSARY.md
- Capture guidance only when user is taking new photo: read CAPTURE.md
- Printing guidance only when user wants physical prints: read PRINTING.md
- Final checklist before delivery: read CHECKLIST.md
