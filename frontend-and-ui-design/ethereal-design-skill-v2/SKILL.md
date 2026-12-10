---
name: ethereal-design
description: Ethereal visual direction for airy, weightless, delicate, transcendent, serene, misty, luminous, romantic, or otherworldly posters, editorials, identities, interfaces, photography, products, and art direction.
---

# Ethereal Design

Use **Ethereal** as a visual system, not a preset. The target is an atmosphere of delicacy, tranquility, transcendence, impermanence, and weightlessness achieved through composition, light, material, typography, imagery, and restraint.

Ethereal is primarily **emotion and atmosphere**, unlike Minimalism's functional reduction; it is serene and harmonious rather than Dreamcore's unsettling surrealism or Soft Grunge's distressed rebellion. Its artistic lineage can be treated as a source of visual behavior: Romanticism contributes the sublime and emotional relationship with nature; Pre-Raphaelite work contributes narrative image-making, detailed naturalism, and emotionally charged beauty; Pictorialist photography contributes soft focus and manipulated atmosphere; Spiritualist art contributes suggestion of the imperceptible through light and abstraction.

## 1. Establish the emotional thesis

Choose one dominant mechanism:

- **Air** — openness, breath, sparse fields, suspended forms.
- **Mist** — diffusion, veils, fogged distance, disappearing edges.
- **Light** — halos, backlight, haze, luminous openings, bloom.
- **Impermanence** — dissolving gradients, reflections, smoke, water, clouds, transient states.
- **Transcendence** — scale shifts, vast landscapes, suspended subjects, ambiguous depth.

Allow at most two supporting mechanisms.

Then define the emotional target in one phrase, such as *quiet transcendence*, *tender melancholy*, *morning stillness*, or *serene escape*.

Completion criterion: one primary mechanism and one emotional target are explicit and both influence later decisions.

## 2. Lock the composition

Before decorative treatment, define:

- medium and aspect ratio;
- focal subject or typographic anchor;
- primary axis or spatial flow;
- approximate element positions;
- negative-space geometry;
- depth layers;
- cropping;
- visual hierarchy.

Treat negative space as an active material: it should create breath, pause, silence, or freedom rather than merely leave unused canvas.

Prefer asymmetry or carefully controlled imbalance when it improves atmosphere. Use extreme scale contrast when it communicates transcendence: a tiny subject in a vast field can be more ethereal than adding symbolic decoration.

Completion criterion: the composition can be sketched from the specification without inventing hierarchy or placement.

## 3. Build the visual lexicon

Coordinate five systems rather than applying effects independently:

### Color + light
Default to low-saturation, softly related hues. Core families are **mist blue, lavender, blush/peach, pearl/cream**. The supplied research gives `#B5C7EB` for Misty Blue, `#E6E6FA` for Lavender, `#F7E7CE` for Blush/Peach, and `#FEFEFE` for Pearl White.

Blend rather than hard-split adjacent colors. Use a dark desaturated anchor only when hierarchy requires it.

### Texture + overlays
Use physical or digital analogues of gauze and diffusion:

- translucent fabric;
- frosted glass;
- vellum;
- silk;
- soft-focus bloom;
- subtle film grain;
- wet-pigment pooling;
- faint light leaks;
- atmospheric haze.

Texture must remain subordinate to the focal hierarchy.

### Typography
Use one expressive editorial serif and, when needed, one highly legible supporting sans-serif.

Preferred serif direction: Cormorant Garamond Light, EB Garamond Light, or a comparable high-contrast/light serif. Prefer generous tracking, thin weights, intentional line breaks, oversized display type, and restrained metadata.

For interfaces, pair the display serif with a legible UI sans-serif. The research blueprint uses Inter Light for this role.

### Shadows + depth
Prefer **feathered shadows** and subtle rim highlights. Avoid hard anchoring unless grounding is conceptually important. Floating panels should gain separation through soft shadow, thin border, or edge light without looking physically heavy.

### Imagery
Prefer:

- blurred forests, mountains, skies, and landscapes;
- translucent fabric moving through air;
- moon/stars and restrained celestial imagery;
- smoke, water reflections, drifting clouds;
- soft-focus portraiture;
- empty landscapes and abstract atmospheric scenes.

Choose subjects that imply fragility, transience, openness, or escape.

Completion criterion: every major visual decision belongs to at least one of these five systems, and the systems reinforce the same emotional thesis.

## 4. Control contrast and legibility

Ethereal softness must not become visual ambiguity.

For non-interactive visual work, selectively soften edges while preserving one or more crisp anchors: typography, silhouette, geometry, or focal detail.

For digital interfaces, treat contrast as a hard functional constraint. The supplied research specifies WCAG 2.2 targets of **4.5:1 for normal text and 3:1 for large text**. Low-contrast pastel text directly on dynamic images is not an acceptable default.

When a translucent panel contains text:

1. stabilize the background with a semi-opaque tint/overlay;
2. use a sufficiently opaque text zone;
3. add border/highlight separation if necessary;
4. validate contrast over realistic background states.

The research describes a common mitigation as a semi-opaque overlay around 20–30% opacity, or a much more opaque panel when necessary.

Completion criterion: every functional text element has a stable contrast strategy, not merely an aesthetically plausible one.

## 5. Use glassmorphism as an accent, not an identity

For digital work, glassmorphism is a translation of the ethereal physical language into a screen:

- translucent white or tinted panel;
- backdrop blur;
- thin border;
- feathered shadow;
- visible but softened background.

Use it selectively for navigation, modals, hero cards, or high-priority cards rather than covering the entire interface.

Use moderate blur, approximately **5–15px**, and avoid stacking many blurred layers.

The research blueprint gives a representative panel treatment around `rgba(255,255,255,0.15)` with `backdrop-filter: blur(10px)` plus a thin border; treat these as reference values, not universal constants.

Completion criterion: every glass layer has a functional reason, a legibility strategy, and a performance budget.

## 6. Design motion as weightlessness

For interfaces and motion direction, use:

- slow fades;
- gentle blur transitions;
- drifting parallax;
- subtle lifts;
- gradual opacity changes;
- breathing/pulsing forms that emerge smoothly.

Use slow-in/slow-out easing rather than linear motion. The supplied Lumen blueprint uses approximately:

- screen transitions: 500ms;
- modal presentation: 350ms;
- micro-interactions: 200ms;
- easing around `cubic-bezier(0.25, 0.1, 0.25, 1.0)`.

Treat these as starting references, then adjust for interaction importance.

Keep blur intensity static where possible; animating blur is expensive. Respect reduced-motion/reduced-transparency preferences.

Completion criterion: motion has a defined timing language and every animated property supports spatial or emotional continuity.

## 7. Adapt by medium

### Poster / editorial
Prioritize image + typography + spatial composition + tactile finish. Use conceptual cropping, large quiet fields, small metadata, and print-like imperfection.

### Fashion / photography
Prioritize actual material response: chiffon, silk, hair, skin, haze, backlight, shallow depth, atmospheric perspective. Favor believable optical softness over synthetic fantasy effects.

### Brand identity
Translate ethereality into reproducible rules: type pairing, palette, spacing, image treatment, graphic motif, material system. Avoid one-off effects that cannot scale.

### Web / UI
Preserve semantic hierarchy, interaction clarity, accessibility, responsive behavior, performance, and reduced-motion/reduced-transparency fallbacks. Atmosphere is secondary to function.

### Product / skincare
Use tactile materials, luminous surfaces, soft natural light, botanical or mineral references, refined serif typography, and restrained packaging composition.

### Album / ambient music
Use atmosphere, scale, sparse typography, fog, reflections, celestial or abstract imagery, and one strong emotional image.

### Art direction / image generation
Define the physical world, then specify light, material, subject, composition, typography, and finish. Avoid generic "dreamy" language when a visible mechanism can be named instead.

Completion criterion: the treatment uses constraints native to the medium rather than copying the same effect stack everywhere.

## 8. Make impermanence visible

Use visual states that imply transition rather than fixed solidity:

- dissolving edges;
- smoke;
- ripples;
- reflections;
- cloud layers;
- translucent fabrics;
- fading gradients;
- partially obscured forms;
- moments caught between visibility and disappearance.

This is a core differentiator. Ethereal is not simply pale; it often suggests that the subject is fleeting.

Completion criterion: at least one material, compositional, or temporal decision communicates impermanence when the concept calls for transcendence or fragility.

## 9. Remove the cheapness

Before finalizing, inspect for these failures:

- pastel overload;
- generic fantasy symbols;
- indiscriminate blur;
- too many translucent layers;
- delicate type that becomes unreadable;
- busy backgrounds behind low-contrast text;
- "Instagram filter" color grading;
- decorative mist with no compositional purpose;
- excessive softness that destroys focal hierarchy.

Replace effect accumulation with hierarchy, material specificity, asymmetry, scale, and controlled contrast.

Completion criterion: every retained effect has a reason tied to atmosphere, hierarchy, material, narrative, or function.

## 10. Produce the final specification

For an image/design prompt, write in this order:

1. medium + format;
2. emotional thesis;
3. composition + negative space;
4. subject/environment;
5. palette + tonal behavior;
6. light behavior;
7. materials/textures/overlays;
8. typography;
9. depth/shadows;
10. finishing treatment;
11. functional constraints when applicable.

Use observable language. Replace "beautiful, dreamy, aesthetic" with statements about scale, opacity, edge behavior, light direction, material response, spacing, and color relationships.

Completion criterion: another designer or image model can execute the specification without resolving major creative decisions.

## Final Quality Gate

Pass only when all applicable checks are satisfied:

- **Emotion:** the intended feeling is clear before details are inspected.
- **Air:** negative space actively shapes the composition.
- **Transcendence:** at least one decision creates weightlessness, scale, ambiguity, or escape.
- **Material:** softness has a believable physical or optical cause.
- **Typography:** hierarchy and readability are intentional.
- **Contrast:** functional text has a stable legibility strategy.
- **Restraint:** effects are few, coordinated, and purposeful.
- **Specificity:** the result cannot be summarized as merely "pastel + blur."
- **Medium fit:** the design respects the constraints of its medium.
- **Finish:** texture and imperfections support the atmosphere rather than announcing themselves.
