---
name: prompt-kit-lookbook-real
description: Generates a precise 4K editorial fashion prompt based on a shared aesthetic, anchored by strict constraints to enforce ground-truth photorealism and avoid synthetic artifacts.
disable-model-invocation: true
---

A skill for turning visual DNA into a reliable, structured AI image-generation prompt. Predictability comes from separating the stylistic aesthetic from the rigid technical constraints that enforce realism, anchored by the **Leading Words** `muted-editorial` and `raw-photographic`.

## Information Hierarchy

This skill relies on **Steps** (the order of construction) and a core **Reference** block. The **Steps** make the process deterministic; the **Reference** ensures the aesthetic and the anti-"slop" details are consistently encoded.

### Steps

**Step 1: Extract the visual DNA from the user's subject.**
Ask the user to define the model (gender, hairstyle, expression) and the specific wardrobe pieces they want. Cross-reference this against the `muted-editorial` reference below. If a piece of clothing is missing, substitute it while maintaining the same fabric texture, silhouette, and color palette.
*Completion criterion:* The subject and outfit are fully translated into descriptive text matching the `muted-editorial` base.

**Step 2: Build the immersive set and lighting.**
Apply the static set constraints from the **Reference** block: "minimalist off-white studio backdrop, soft diffused natural window light, floor scattered with dried wild yellow flowers, tall stalks of dried wheatgrass, grey stones, and patches of green moss." Do not allow deviations unless explicitly requested.
*Completion criterion:* The environmental details and soft daylight setup are fully drafted.

**Step 3: Inject `raw-photographic` realism modifiers.**
This is the deterministic guardrail against synthetic output. Before adding standard technical specs, explicitly append descriptors for real-world material physics and human biology: "skin texture with visible pores and subtle natural variations, unretouched natural matte finish, fine facial hair and natural micro-expressions; fabric drapes with real-world weight and physics; natural light falloff with ambient room bounce, no artificial glossy highlights."
*Completion criterion:* The list of biological and physical modifiers is completely integrated into the subject's description.

**Step 4: Apply technical lens and sensor constraints.**
Add the technical framing: "Shot on a medium format camera (e.g., Hasselblad) with a full-frame 85mm lens, raw photo format, 4k ultra-high resolution, visible fabric weaves and micro-fibers, true optical bokeh with real lens distortion, sharp edge-to-edge micro-detail on biological surfaces."
*Completion criterion:* Technical modifiers are appended to the end of the draft.

**Step 5: Assemble the final prompt.**
Wrap the subject, wardrobe, `raw-photographic` realism constraints, set, lighting, and technicals into a single cohesive paragraph. Prefix it with the leading words to prime the model's pretrained biases toward realistic editorial photography.
*Completion criterion:* A fully formatted generation prompt that strictly adheres to the identified visual DNA and photorealism guardrails, free of conflicting descriptions.

### Reference

**`muted-editorial` Signature (Base Aesthetic):**
- **Subject Styling:** Oversized, relaxed silhouettes. Layered neutral colors (creams, beiges, olives, browns, pale sages, muted dusty blues). Natural, breathable fabrics (linen, ribbed cotton, silk, denim). Minimal accessories (small gold hoop earrings, silk scarves, subtle necklaces).
- **Subject Psychology:** Calm, stoic, and neutral facial expressions. Hands resting loosely in pockets or softly clasped. Diverse casting but a uniform, relaxed posture. 
- **Color Palette:** Earth-toned and muted neutrals. Avoid harsh bright colors or neons by prompting for the specific earthy tones instead.
- **Environment & Props:** A minimalist white photography studio. Dried botanical organic props laid at the feet (dried grass, moss, sandy patches, yellow wildflowers, stones). 
- **Lighting:** Soft, diffused, natural-looking window light. Even illumination with minimal harsh shadows (creating a soft atmosphere over sharp contrast).

**`raw-photographic` Anchor (Anti-Synthetic Guardrails):**
- **Skin and Biology:** Specifically request "natural skin texture with visible pores, subtle facial asymmetry, natural flyaway hairs, unretouched skin with slight natural blemishes and pigmentation variations".
- **Material Physics:** Request "matte natural finish on fabrics, real-world weighted drape that obeys gravity, woven fabric textures clearly visible, no synthetic gloss or plastic-like sheen on any surface".
- **Lighting Physics:** Request "realistic ambient light bounce, natural shadow gradients, physically accurate specular highlights that match the environment's soft window light".
- **Composition:** Request "authentic camera sensor grain, true optical depth-of-field with natural focal plane falloff, natural soft vignetting".

### Failure Modes

- **The Synthetic Surface Trap (Premature Completion):** This is the primary failure mode that produces "AI slop". If the agent executes Step 2 and Step 4 but **skips Step 3**, the resulting image will have waxy, airbrushed skin and plastic-looking fabrics. The fix: enforce the completion criterion of Step 3 relentlessly; require the word "pores" and "fabric weave" in the final prompt string before considering it done.
- **The "Over-saturated" Trap (Negation):** Explicitly banning bright colors backfires by naming them. Instead, prompt the **Positive**: specifically ask for an "earthy, muted color palette" so vibrant colors are never spoken into the context.
- **The "Make it real" No-op:** "Make it look real" is a **no-op** because the AI model is already attempting to be photorealistic by default. Its failure is in micro-textures. Explicitly demanding "micro-fibers, visible pores, and natural skin variations" converts a fuzzy instruction into a binary, checkable constraint.

### Pruning Check
Every description in **Step 3**, **Step 4**, and the **Reference** block is live and directly translates to an observable visual element that prevents AI artifacts. Deleting any specific texture request (such as "visible skin pores" or "matte natural finish") would remove the specific guardrail that distinguishes a believable photograph from a synthetic rendering.
