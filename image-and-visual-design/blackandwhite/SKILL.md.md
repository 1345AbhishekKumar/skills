---
name: monochrome-image
description: Use when the user wants to create a black-and-white or monochrome image, convert an existing image to black and white, apply a photographic monochrome look, or emulate a specific black-and-white photographic aesthetic such as film noir, fine-art silver gelatin, documentary, editorial, high-key, low-key, or dramatic film. Also use when another image-generation or image-editing workflow needs intentional monochrome treatment.
---

# Monochrome Image

## Purpose

Create or transform imagery into **intentional monochrome photography**.

The goal is not simple grayscale conversion. Treat black-and-white as a photographic interpretation in which color information is removed so that **luminance, light, shadow, form, texture, composition, and emotional intent** become the primary visual language.

The governing principle is:

> **Color removal is the beginning of monochrome interpretation, not the finished result.**

Use the user's requested mood, subject, lighting, composition, and reference image as the source of truth. Preserve important visual identity unless the user explicitly requests a transformation.

---

## Execution Model

Every run follows this sequence:

1. **Determine intent**
2. **Analyze the image or requested scene**
3. **Choose the monochrome strategy**
4. **Construct the tonal hierarchy**
5. **Shape contrast and dynamic range**
6. **Control texture and photographic character**
7. **Preserve subject identity and composition**
8. **Perform a final monochrome quality check**

Do not treat these as independent filters. Each decision should support the same visual intent.

### Completion criterion

The image is complete only when:

- the image is unmistakably monochrome;
- the tonal hierarchy supports the intended subject and mood;
- important subject separation survives removal of color;
- highlights and shadows have intentional placement;
- skin, fabric, architecture, foliage, or other important surfaces retain useful tonal differentiation;
- contrast is appropriate to the requested photographic style;
- texture and grain, when present, look photographic rather than decorative;
- the original composition and subject identity remain intact unless intentionally changed;
- the result looks like a deliberately photographed black-and-white image rather than a color image with saturation set to zero.

---

# 1. Determine Intent

First identify what the monochrome treatment is supposed to accomplish.

Use the strongest explicit user signal.

### Common intentions

**Natural documentary**
- restrained contrast
- broad midtone range
- realistic texture
- controlled highlights and shadows
- minimal stylization

**Fine-art**
- deliberate tonal placement
- rich blacks
- nuanced midtones
- carefully controlled highlights
- strong attention to surface and materiality

**Editorial / fashion**
- clean tonal separation
- sculpted skin and fabric
- controlled contrast
- sophisticated highlight roll-off
- minimal artificial effects

**Dramatic / cinematic**
- strong luminance separation
- deeper shadows
- selective highlights
- directional light
- controlled negative space

**Film noir**
- pronounced light-shadow structure
- hard or directional lighting
- deep blacks
- selective highlight regions
- graphic silhouettes
- atmospheric tension

**High-key**
- predominantly light tonal values
- soft shadows
- gentle contrast
- preserved highlight detail
- bright visual atmosphere

**Low-key**
- predominantly dark tonal values
- concentrated highlights
- deep but intentional shadows
- strong subject isolation

**Vintage / analog**
- film-like tonal response
- restrained digital sharpness
- organic grain
- subtle tonal imperfections
- appropriate black and highlight behavior

If the user provides a reference image, derive the intended monochrome character from the reference rather than imposing a generic preset.

---

# 2. Analyze the Source

For an existing image, inspect:

- dominant luminance regions;
- brightest highlights;
- darkest shadows;
- skin tones;
- clothing colors;
- background luminance;
- foreground/background separation;
- texture;
- edges and geometric forms;
- leading lines;
- negative space;
- areas where color currently creates separation.

For a new image, perform the same analysis conceptually before generating it.

### Critical question

Ask:

**Which objects would become visually similar if their colors were removed?**

This determines whether channel-based tonal separation is required.

For example:

- red clothing and green foliage can have similar grayscale luminance;
- blue sky may become too similar to darker subjects;
- red skin and surrounding warm tones may collapse together;
- colorful objects may lose their hierarchy after naïve grayscale conversion.

When this happens, use channel mixing or deliberate lighting rather than accepting the default grayscale relationship.

---

# 3. Choose the Conversion Strategy

Select the simplest strategy capable of achieving the intended result.

## Strategy A — Luminosity Conversion

Use when:

- the source already has strong luminance separation;
- the user requests a natural black-and-white conversion;
- no specific film or tonal interpretation is requested;
- color relationships are not critical.

Conceptually convert RGB information into luminance while preserving perceived brightness relationships.

This is the baseline, not the default artistic endpoint.

---

## Strategy B — Channel Mixing

Use when color relationships materially affect the image.

Treat RGB channels as virtual photographic filters.

Adjust channel contributions so that visually important objects separate tonally.

Examples:

- manipulate blue contribution to control sky brightness;
- manipulate red contribution to control skin, warm objects, or foliage relationships;
- manipulate green contribution to control vegetation and similar midtone subjects.

The objective is **tonal separation**, not arbitrary channel manipulation.

Never alter a channel simply because the resulting image looks more dramatic. Every channel decision must serve subject hierarchy or mood.

---

## Strategy C — Tonal Curve / Film Response

Use when the user requests:

- film-like character;
- vintage black and white;
- specific photographic stocks;
- fine-art printing;
- soft analog rendering;
- gritty documentary rendering;
- cinematic contrast.

Shape the tonal response deliberately.

### Soft response

Use:

- gentle shadow transition;
- moderate contrast;
- smooth midtones;
- restrained highlight compression.

Suitable for:

- portraiture;
- fine-art;
- nostalgic photography;
- soft editorial work.

### Neutral response

Use:

- balanced shadows;
- natural midtones;
- controlled highlights;
- moderate global contrast.

Suitable for:

- documentary;
- street photography;
- general photographic conversion.

### Aggressive response

Use:

- stronger separation between dark and light;
- deeper blacks;
- compressed or controlled highlights;
- stronger graphic structure.

Suitable for:

- noir;
- dramatic editorial;
- cinematic scenes;
- architectural imagery.

---

# 4. Build the Tonal Hierarchy

Use the **Zone System** as the conceptual framework.

Think of the image as a tonal map ranging from:

- **Zone 0** — absolute black;
- dark zones — deep shadows;
- middle zones — primary subject and structural information;
- light zones — highlights;
- **Zone X** — pure white.

Do not attempt to force every image to contain every zone.

Instead, determine which zones matter to the visual statement.

### Tonal placement rules

A subject requiring strong texture should retain enough tonal separation to reveal its surface.

A silhouette may intentionally collapse into deep shadow.

A bright object may approach white when it is meant to function as a visual anchor.

Important skin, fabric, architecture, or environmental details should not disappear merely because stronger contrast looks dramatic.

The tonal hierarchy must serve **visual intent before technical completeness**.

---

# 5. Control Contrast

Contrast is a compositional tool.

Do not use maximum contrast by default.

### Soft contrast

Use for:

- intimate portraits;
- delicate fine-art work;
- soft window light;
- nostalgic imagery.

Maintain:

- smooth gradients;
- open shadows;
- gentle highlights.

### Medium contrast

Use for:

- documentary;
- editorial;
- street;
- general-purpose monochrome.

Maintain:

- readable shadows;
- defined midtones;
- controlled highlights.

### High contrast

Use for:

- noir;
- dramatic portraits;
- cinematic scenes;
- graphic architecture.

Maintain:

- intentional black regions;
- concentrated highlights;
- clear subject separation.

High contrast must remain controlled. **Crushed blacks and clipped whites are not automatically photographic sophistication.**

---

# 6. Protect Highlight and Shadow Information

Evaluate both ends of the tonal range independently.

### Shadows

Choose between:

- open shadows with visible texture;
- dense shadows with reduced detail;
- intentional black silhouettes.

### Highlights

Choose between:

- fully preserved highlight texture;
- gently compressed highlights;
- selective near-white accents;
- intentional pure-white areas.

Prefer smooth highlight roll-off for portraits and fine-art imagery unless the requested style explicitly calls for harsh clipping.

Avoid global shadow lifting merely to reveal everything. Some darkness is compositional information.

---

# 7. Preserve Materiality

Monochrome shifts attention toward physical surface and form.

Prioritize realistic differentiation between:

- skin;
- hair;
- fabric;
- stone;
- metal;
- wood;
- glass;
- paper;
- foliage;
- clouds;
- water.

Texture should emerge naturally from lighting and tonal separation.

Do not fabricate excessive pores, scratches, grain, dust, or micro-detail simply because the image is monochrome.

The image should feel **photographic**, not artificially sharpened.

---

# 8. Grain and Analog Character

Add grain only when the intended aesthetic benefits from it.

### Fine grain

Suitable for:

- elegant portraiture;
- fine-art;
- editorial;
- fine-grain film aesthetics.

### Medium grain

Suitable for:

- documentary;
- street photography;
- vintage editorial.

### Heavy grain

Suitable for:

- gritty reportage;
- high-speed-film aesthetics;
- raw cinematic imagery.

Grain must vary naturally across tonal regions.

Avoid:

- uniform digital noise;
- oversized grain;
- obvious repeated patterns;
- excessive sharpening underneath grain.

Grain is a material characteristic, not a substitute for photographic texture.

---

# 9. Photographic Style Profiles

When the user requests a recognizable monochrome character, use the following conceptual profiles.

## Fine-Art Silver Gelatin

Prioritize:

- rich blacks;
- extensive midtone separation;
- smooth tonal transitions;
- fine detail;
- subtle grain;
- tactile photographic character;
- restrained highlights.

The result should feel like a carefully printed darkroom photograph.

## Documentary Film

Prioritize:

- realistic luminance;
- moderate-to-high contrast;
- natural skin;
- visible texture;
- organic grain;
- restrained manipulation.

The image should feel observed rather than cosmetically processed.

## Classic Portrait

Prioritize:

- flattering skin tones;
- controlled highlights;
- gentle shadow transitions;
- medium contrast;
- realistic facial texture;
- separation between hair, skin, and background.

## Cinematic Noir

Prioritize:

- directional light;
- deep blacks;
- selective highlights;
- silhouettes;
- negative space;
- graphic geometry;
- atmospheric contrast.

## High-Key Monochrome

Prioritize:

- bright tonal distribution;
- soft shadows;
- subtle contrast;
- luminous skin;
- clean backgrounds.

## Low-Key Monochrome

Prioritize:

- dark tonal distribution;
- controlled highlights;
- subject isolation;
- deep shadows;
- restrained midtones.

## Vintage Analog

Prioritize:

- film-like tonal curve;
- organic grain;
- slightly imperfect tonal behavior;
- restrained digital sharpness;
- authentic photographic texture.

Do not combine style profiles indiscriminately. If the user requests multiple styles, identify the dominant intent and use the others only where they support it.

---

# 10. Preserve Identity and Composition

When transforming an existing image:

Preserve:

- facial identity;
- body proportions;
- pose;
- framing;
- perspective;
- camera angle;
- clothing;
- environment;
- object geometry;
- important textures.

The transformation is primarily **tonal**, unless the user explicitly requests additional visual changes.

Do not redesign the image simply because monochrome would allow it.

---

# 11. Reference Image Matching

When a reference image is supplied, separate:

### Style DNA

Extract:

- tonal distribution;
- black density;
- highlight behavior;
- contrast;
- grain;
- sharpness;
- texture;
- lighting character;
- background treatment;
- photographic era.

### Subject Content

Treat separately:

- person;
- clothing;
- object;
- environment;
- pose;
- composition.

Transfer the **style DNA** without unnecessarily copying unrelated subject content.

If the reference is already black and white, match its tonal behavior rather than merely converting the new image to grayscale.

---

# 12. Generation Mode

When creating a new black-and-white image from text:

Build the image natively as monochrome photography.

Specify:

- subject;
- composition;
- camera perspective;
- lighting;
- tonal hierarchy;
- contrast;
- texture;
- photographic character;
- background;
- intended emotional effect.

Do not describe a normal color photograph and append “black and white” as an afterthought.

Instead, construct the scene around luminance relationships from the beginning.

Example reasoning:

> The subject must separate from the background primarily through luminance, edge definition, and directional light rather than hue.

---

# 13. Existing Image Transformation Mode

When an existing image is supplied:

### Pass 1 — Preserve

Lock:

- identity;
- composition;
- geometry;
- pose;
- major objects.

### Pass 2 — Interpret

Determine:

- luminance hierarchy;
- color-to-gray relationships;
- tonal conflicts;
- important textures.

### Pass 3 — Convert

Choose:

- luminosity;
- channel mixing;
- or a combined approach.

### Pass 4 — Sculpt

Adjust:

- tonal curve;
- contrast;
- shadow density;
- highlight roll-off;
- local separation.

### Pass 5 — Character

Apply only requested or justified:

- grain;
- film response;
- analog materiality;
- print character.

### Pass 6 — Verify

Check the final image against the user's original intent.

---

# 14. Anti-Patterns

Prefer positive instructions over prohibition.

Use these principles:

- **Intentional** instead of generic.
- **Tonal separation** instead of arbitrary contrast.
- **Controlled blacks** instead of simply crushing shadows.
- **Preserved highlight structure** instead of blindly maximizing exposure.
- **Organic grain** instead of digital noise.
- **Photographic texture** instead of artificial detail.
- **Channel-aware conversion** instead of assuming luminosity conversion is sufficient.
- **Style-specific tonal behavior** instead of a universal monochrome preset.

A monochrome image is successful when its tonal decisions are explainable by the visual intention.

---

# 15. Final Quality Gate

Before completing the image, evaluate:

### Monochrome

- Is all meaningful color information removed or intentionally subordinated?
- Does the image read immediately as monochrome photography?

### Tonality

- Is there a deliberate black point?
- Is the highlight point intentional?
- Are the midtones carrying the subject?
- Are important regions sufficiently separated?

### Composition

- Do light and dark guide the eye?
- Are negative spaces meaningful?
- Are shapes, lines, and forms stronger after color removal?

### Materiality

- Does texture look physically plausible?
- Does grain, if present, resemble photographic grain?
- Does the image retain natural surface character?

### Subject

- Is identity preserved?
- Are important details still readable?
- Has monochrome strengthened rather than weakened the subject?

### Style

- Does the result match the requested photographic tradition?
- Does the tonal curve support the mood?
- Is the contrast appropriate?

### Intent

The final image must communicate a clear reason for being black and white.

If the result could be described as **“the same color image, but desaturated,”** the monochrome interpretation is incomplete.

---

# Core Principle

**See in tones before rendering in tones.**

Black-and-white photography is an intentional translation of visual information from color into luminance, contrast, texture, form, and light. The conversion method is secondary to the visual statement.

The skill therefore optimizes for **tonal intent, not grayscale compliance**.