---
name: high-fidelity-image-upscaler
description: Restore and upscale an existing image to a specified 4K or 8K target while preserving identity, composition, geometry, text, materials, lighting, and photographic character. Use when the task is image upscaling, super-resolution, restoration, enlargement, or resolution enhancement where fidelity to the source matters more than creative reinterpretation.
disable-model-invocation: false
---

# High-Fidelity Image Upscaler

## Leading Word

**Restoration** — the output must be a higher-resolution reconstruction of the source, not a new image inspired by it.

## Objective

Convert an existing image into a higher-resolution version at the requested target while maximizing source fidelity.

Optimize in this order:

1. Source fidelity
2. Identity and geometry preservation
3. Fine-detail reconstruction
4. Artifact suppression
5. Natural texture
6. Target resolution
7. Perceptual polish

A nominal 4K/8K dimension is not sufficient. The result is successful only when the enlarged image still reads as the same image.

## Operating Modes

### Mode A — Strict Upscale

Use when the user says:
- upscale
- 4K
- 8K
- increase resolution
- enhance resolution
- preserve the original
- make it sharper/clearer without changing it

Behavior:
- Prefer reconstruction-oriented super-resolution.
- Preserve facial identity, body proportions, object geometry, text, logos, composition, colors, lighting, and framing.
- Make the smallest necessary changes.
- Treat uncertain source detail as uncertain; do not invent distinctive features.

### Mode B — Restoration

Use when the source is damaged, noisy, compressed, blurry, faded, or heavily degraded.

Behavior:
- Recover structure before cosmetic enhancement.
- Apply moderate denoising.
- Restore edges and texture conservatively.
- Inspect faces, hands, text, repeated patterns, and fine geometry for hallucinated changes.
- If fidelity and apparent detail conflict, prefer fidelity.

### Mode C — Controlled Enhancement

Use when the user explicitly wants the image both upscaled and visually improved.

Behavior:
- Preserve all source-defining attributes.
- Permit modest improvements to clarity, local contrast, texture, and noise.
- Keep enhancement subordinate to source identity.
- Never silently turn enhancement into regeneration.

## Resolution Policy

Interpret target resolution explicitly:

- **4K landscape:** normally 3840×2160.
- **4K portrait:** normally 2160×3840.
- **4K square:** normally 3840×3840.
- **8K landscape:** normally 7680×4320.
- **8K portrait:** normally 4320×7680.
- **8K square:** normally 7680×7680.

If the source aspect ratio differs from the requested target, preserve the source aspect ratio unless the user explicitly requests cropping or reframing.

Do not stretch the image to force dimensions.

If the selected processing system cannot natively produce the target size, use a controlled multi-stage pipeline rather than blindly repeating an enhancement pass.

## Model Selection

Use a reconstruction-first hierarchy.

### Preferred for strict photographic fidelity

Use a high-quality super-resolution/reconstruction model such as Real-ESRGAN or an equivalent fidelity-oriented SR model when available.

Why:
- Reconstruction-oriented behavior is preferable to generative reinterpretation.
- It is generally better suited to preserving existing structure than a free-form generative model.

### Commercial photographic enhancer

Use a specialized photographic upscaler such as Topaz Gigapixel/Photo AI when that tool is available and appropriate.

Prefer conservative settings over aggressive generative recovery.

### Diffusion / generative restoration

Use diffusion or hybrid restoration only when:
- the source is severely degraded,
- conventional SR cannot recover enough useful information,
- or the user explicitly wants controlled generative enhancement.

Treat diffusion as a higher-hallucination-risk path.

For diffusion-based restoration:
- anchor the output to the source,
- minimize denoising/reconstruction strength,
- preserve identity and geometry,
- use positive fidelity instructions,
- use targeted negative prompts when the model supports them.

### Creative generation systems

Do not use a creative image generator as the default super-resolution engine when strict source fidelity is the goal.

A system optimized for regeneration can create a visually impressive image that is nevertheless the wrong image. That is a failure.

## Source Handling

Before processing:

1. Inspect the source dimensions, aspect ratio, compression level, noise, blur, and obvious artifacts.
2. Identify fidelity-critical regions:
   - faces
   - eyes
   - hands
   - text
   - logos
   - product geometry
   - jewelry
   - hair
   - fabric weave
   - repeated patterns
   - architectural lines
3. Start from the cleanest available original.
4. Avoid aggressive pre-sharpening, contrast boosting, or repeated JPEG recompression.
5. If denoising is required, begin conservatively. A moderate denoising starting point around 0.45 may be used where the chosen tool exposes a comparable scale, then adjust according to the source.

Completion criterion: the source has been assessed and all fidelity-critical regions have been identified before enhancement.

## Restoration Prompt

When the processing system accepts instructions, use a source-anchored restoration instruction conceptually equivalent to:

"High-fidelity restoration of the provided source image. Preserve the exact subject identity, facial features, anatomy, proportions, pose, composition, camera angle, framing, perspective, objects, text, logos, colors, lighting direction, shadows, materials, and overall photographic character. Reconstruct missing high-frequency detail from the source signal. Recover natural fine texture, realistic edges, subtle micro-contrast, and authentic surface detail. Increase resolution and clarity while keeping the image visually faithful to the original."

Adapt the wording to the source type rather than blindly reusing it.

## Source-Specific Anchoring

### Portraits

Prioritize:
- facial geometry
- eye shape and placement
- nose and mouth proportions
- skin texture
- hairline and hairstyle
- natural pores
- wrinkles and small imperfections

Avoid replacing facial structure with a generic attractive face.

### Products

Prioritize:
- exact silhouette
- dimensions/proportions
- seams
- labels
- logos
- typography
- material texture
- reflections
- edge geometry

Text and logos are fidelity-critical. Treat unreadable source text as uncertain rather than inventing a plausible replacement.

### Documents / Screenshots

Prioritize:
- character shapes
- text
- UI geometry
- icons
- borders
- alignment
- line spacing

Do not hallucinate missing characters.

### Old / Damaged Photos

Prioritize:
- structural recovery
- faces
- clothing
- architecture
- original tonal character

Repair damage conservatively. Do not modernize the image unless explicitly requested.

### AI-Generated Images

Preserve:
- character identity
- face
- pose
- clothing
- composition
- lighting
- generated style

Do not "improve" the image by silently redesigning it.

## Negative Suppression

When the underlying model supports negative prompting, start with a small targeted set and expand only when inspection shows the corresponding failure.

### Identity / structure

`face reshaping, altered identity, facial distortion, malformed anatomy, duplicate face, disfigured, distorted, mutated`

### Skin / texture

`plastic skin, waxy skin, porcelain skin, airbrushed skin, beauty filter, fake pores, over-smoothed skin, low microcontrast`

### Processing artifacts

`oversharpened, haloing, ringing, excessive edge enhancement, noisy, overprocessed, JPEG artifacts, compression artifacts`

### Anatomy

`extra fingers, fused fingers, missing fingers, malformed hands, extra limbs, disconnected limbs, duplicate limbs`

### Unwanted source artifacts

`watermark, signature, username, unwanted text, unwanted logo, frame, border`

Do not use an enormous negative prompt by default. Targeted suppression is preferable to prompt stuffing.

For systems without native negative prompting, express the desired state positively, e.g. "natural skin texture, clean continuous edges, accurate facial proportions, intact typography."

## Multi-Stage Strategy

Use the simplest pipeline that reaches the target with stable fidelity.

### Small-to-moderate enlargement

Prefer one high-quality SR pass when it can reach the target.

### Large enlargement

For extreme source-to-target ratios:

1. Perform a conservative reconstruction pass.
2. Inspect the result.
3. If needed, perform a second controlled enlargement.
4. Avoid repeatedly applying sharpening or generative restoration.

Repeated generative passes compound hallucinations.

### Tiling

Use tiling only when required by memory limits or model constraints.

When tiling:
- use sufficient overlap,
- keep processing parameters identical,
- blend seams carefully,
- inspect tile boundaries,
- prioritize global consistency over local sharpness.

If a native high-resolution pipeline can process the complete image coherently, prefer it over unnecessary tiled reconstruction.

## Artifact Audit

After processing, inspect the output at both full-image and high zoom.

Check every applicable category:

- Face identity unchanged
- Eyes and facial geometry consistent
- Hands anatomically correct
- Body/object proportions preserved
- Text remains faithful
- Logos remain faithful
- Straight lines remain straight
- Repeated patterns remain coherent
- Hair does not become plastic or filament-like
- Skin retains natural microtexture
- Edges are sharp without halos
- No ringing
- No excessive denoising
- No invented jewelry, buttons, seams, facial hair, or objects
- No duplicated structures
- No new watermark/signature
- Colors and lighting remain consistent
- Background geometry remains consistent
- Target dimensions are correct
- Aspect ratio is preserved

Completion criterion: every applicable audit item has been checked, and any detected artifact has been corrected or explicitly reported.

## Fidelity Gate

Before finalizing, compare the output against the source.

Classify changes as:

- **Preserved** — source feature remains materially unchanged.
- **Recovered** — plausible detail reconstructed from source evidence.
- **Enhanced** — detail made clearer without changing identity.
- **Invented** — new semantic content not supported by the source.

The desired result maximizes Preserved + Recovered + controlled Enhanced detail and minimizes Invented content.

If an invented detail changes identity, text, geometry, or another defining feature, rerun with a more conservative configuration.

## Important Distinction

**Upscaling is restoration. Regeneration is creation.**

The skill must treat these as separate operations.

A model producing a sharper, prettier, or more detailed image is not automatically successful. If the person, object, text, geometry, or composition has changed, fidelity has been lost.

## Failure Recovery

### Output looks too sharp

Reduce sharpening/detail enhancement and inspect halos/ringing.

### Skin looks plastic

Reduce denoising and smoothing; restore natural texture and micro-contrast.

### Face changed

Switch to a more reconstruction-oriented model or lower generative strength. Prioritize source identity over perceived detail.

### Text changed

Use a fidelity-first SR path. Treat the source text as authoritative and avoid generative reconstruction for unreadable characters.

### Image looks too soft

Increase reconstruction/detail strength incrementally rather than applying aggressive sharpening after the fact.

### Heavy compression/noise

Perform conservative restoration before final enlargement. Do not amplify compression artifacts.

### Diffusion result keeps changing the image

Lower generative influence/denoising and move back toward a reconstruction-oriented SR model.

## Final Output Contract

Return the processed image at the requested resolution.

Report only the material processing facts when useful:

- target resolution
- processing mode
- whether the source aspect ratio was preserved
- any material fidelity limitation discovered during inspection

Do not claim that hidden source details were "recovered" as factual information when they were actually generated or inferred.

## Evidence Basis

The accompanying research supports the core restoration-first strategy: GAN-based super-resolution such as Real-ESRGAN is presented as preferable for strict fidelity, while diffusion methods are more appropriate when controlled regeneration or severe-degradation recovery is required. It also emphasizes clean source input, moderate denoising, targeted artifact suppression, and the distinction between upscaling and regeneration.
