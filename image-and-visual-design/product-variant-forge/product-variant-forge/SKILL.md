---
name: product-variant-forge
description: Forge product image variants from a single anchor with locked forensic DNA. Use when user wants similar images of a product, sneaker/shirt/apparel showcase, flex/stunt/lifestyle poses, 10 variants to choose from, lock style and propagate to other sides and angles.
---

# Product Variant Forge — Forensic-Locked

> Predictability: anchor → flex → variant → lock → propagate, with forensic DNA locked.

## Leading Words
- **anchor** — source product image + immutable identity tokens
- **flex** — action user describes (wearing, flexing, stunt)
- **variant** — tight divergence, same anchor + forensic DNA
- **lock** — chosen variant's style DNA frozen
- **propagate** — apply locked DNA + forensic DNA to other sides

See `GLOSSARY.md` and `FORENSIC-DNA.md`.

## Steps

### 1. Ingest anchor + flex
Collect ONE product image and short scene description.
Parse product type, 3-5 identity tokens (colorway, material, logo, sole/stitch), flex intent.
Context pointer: identity rules → `PROMPT-BLUEPRINT.md#identity`, forensic defaults → `FORENSIC-DNA.md`

**Completion:** anchor path recorded, product type named, identity tokens listed (3-5), flex verb extracted, forensic DNA acknowledged.

### 2. Forge 10 briefs
Build 10 briefs using `VARIANT-AXES.md` + `FORENSIC-DNA.md`. Every brief MUST contain identity tokens + forensic DNA tokens (soft diffused light, warm greige matte grade, off-white wall + sand/dried grass background, 50-85mm eye-level).

**Completion:** 10 numbered briefs, each contains identity tokens + forensic DNA + distinct axis twist, zero duplicates.

### 3. Render variants — tight loop
Call `container.image_gen` for each brief in parallel, passing anchor image as reference.
Label outputs: Variation 1 ... Variation 10
Present grid, then STOP and ask exactly:
"Which variation do you like the most? Reply with the number, and I will generate more angles and close-ups of that product in the same style."
Hide Steps 4-5 to prevent premature completion.

**Completion:** 10 images rendered and displayed with labels Variation 1-10, selection prompt issued.

### 4. Lock selection
Wait for user number. Extract lock DNA (pose angle, lens/crop, light nuance, background nuance, energy) from chosen variant, merged with forensic DNA.

**Completion:** lock number recorded, 5 DNA tokens listed + forensic DNA confirmed.

### 5. Propagate to other sides
Generate: Front view, Side view, Back view, Top view, Close-up/detail view, Lifestyle/action shot, Alternate background version.
Each uses: [new side anchor] + [identity tokens] + [locked DNA] + [forensic DNA] via template in `PROMPT-BLUEPRINT.md#propagate`.

**Completion:** all 7 views rendered, each verified: identity intact + locked DNA present + forensic grade intact.

## Information Hierarchy
- Top: steps only
- Disclosed: `FORENSIC-DNA.md` (style lock), `VARIANT-AXES.md` (divergence), `PROMPT-BLUEPRINT.md` (prompt building), `GLOSSARY.md` (leading words)
- Co-location: all prompt construction lives in PROMPT-BLUEPRINT.md
