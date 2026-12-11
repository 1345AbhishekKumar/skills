---
name: restore-old-photos
description: "revive old photos — Use when the user wants to restore old photos, repair damaged family photos, remove scratches or tears from a vintage image, fix faded colors or low contrast, colorize black and white photos for modern look, or enhance an uploaded old photograph."
---

# restore-old-photos

## Leading Words
revive, clean plate, true tone, face lock, color pop

## Steps

### 1. Assess
List every visible damage type from the image. Consult GLOSSARY.md for definitions.
- Done when every region has a damage tag: scratch, tear, crease, dust, fading, color-cast, blur.

### 2. Clean plate
Remove physical damage and produce a clean plate. See TECHNIQUES.md for clean plate rules.
- Done when clean plate shows zero scratches, tears, dust spots, and no hallucinated objects added. Every tagged scratch/tear from Step 1 accounted for.

### 3. True tone
Restore tone and color to produce true tone. See TECHNIQUES.md for true tone rules.
- Done when true tone has neutral white balance, restored contrast, faded colors corrected, and skin tones natural. No color cast remains.

### 4. Face lock
Recover faces while locked to original identity. Only if faces exist.
- Done when every face is sharp, face lock holds identity vs original, and no plastic skin.

### 5. Color pop (optional branch)
When user asks for modern look, apply color pop after clean plate + true tone. See TECHNIQUES.md for color pop rules.
- Done when color pop shows natural realistic colors, skin tones natural, no oversaturation, and face lock still holds.

### 6. Export
Output final revive, preserve original, and report what was fixed.
- Done when files delivered: original preserved + restored B&W + colorized version if color pop requested, plus a short change list mapping each Step 1 tag to its fix.

## Reference
- For damage definitions and rules, read GLOSSARY.md — this is the disclosed reference.
- For implementation details that only some branches need, read TECHNIQUES.md. Inline what every branch needs; disclose what only some need.

### Rules (flat peer-set, in-file reference)
- clean plate first, true tone second — never color correct a dirty plate.
- face lock is identity preservation, not beautification.
- keep grain natural — revive keeps texture, does not over-smooth.
- no invention — fill tears with surrounding context, never invent new people or objects.
