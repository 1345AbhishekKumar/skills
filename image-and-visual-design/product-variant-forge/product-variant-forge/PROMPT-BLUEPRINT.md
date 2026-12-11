# Prompt Blueprint — Disclosure for Steps 1, 4, 5

Single source of truth for prompt construction. Co-located: identity, lock, propagate in one file.

## identity — Step 1
Extract from anchor image, never invent. Format:

`identity = [colorway] + [upper material] + [logo placement] + [sole/outsole detail] + [distinct stitching/panel]`

Example sneaker: "white base with red overlays, black breathable mesh upper, red swoosh on lateral side, white midsole, gum herringbone outsole, black laces"

Rule: use verbatim in EVERY variant prompt. This is relentless preservation.

## variant prompt template — Step 3
```
[image: anchor product reference] + text: "same sneaker with identity: {identity tokens}, a boy wearing it, {flex}, {axis twist from VARIANT-AXES.md}, photorealistic, product in sharp focus, keep sneaker exactly identical"
```

No negation. Positive steering only: say what to keep, not "don't change".

## lock — Step 4 DNA format
After user picks #N, output:

```
lock: #4
DNA:
- pose: mid-air side kick, left leg extended
- lens: low-angle 24mm, full-body crop
- light: hard street sun, crisp shadows
- background: concrete rooftop, slight skyline blur
- energy: aggressive stunt flex
```

## propagate — Step 5
New side prompt:

```
[image: new side product image] + text: "same product with identity: {identity tokens}, apply locked DNA: {DNA tokens}, {new side descriptor: side view / back view / top view / detail}, keep sneaker identical to anchor, photorealistic, studio consistency"
```

Verification checklist per output:
- [ ] identity tokens present?
- [ ] locked DNA tokens present?
- [ ] product identical (no color drift)?

If any fails, rerun that side — this is the legwork the completion criterion demands.
