# Ethereal Grammar

## Core Thesis

Ethereal is an emotional and atmospheric design philosophy centered on delicacy, tranquility, weightlessness, transcendence, and impermanence. It is not synonymous with pastel, blur, minimalism, dreamcore, or glassmorphism.

Its visual lineage can be used as a design vocabulary:

- **Romanticism:** sublime nature, emotion, imagination, awe, subjective experience.
- **Pre-Raphaelite practice:** narrative image-making, meticulous natural detail, emotionally charged beauty, text-image relationships.
- **Pictorialism:** soft focus, grain, manipulated printing, atmosphere over literal sharpness.
- **Spiritualist/mediumistic art:** light, abstraction, organic forms, suggestion of the unseen without literal religious symbols.

## Emotional Modes

| Mode | Visual behavior |
|---|---|
| Stillness | large empty field, low density, soft horizon, minimal motion |
| Tenderness | blush warmth, translucent fabric, soft light, intimate scale |
| Transcendence | vast scale, tiny subject, celestial opening, upward or distant gaze |
| Melancholy | cool mist, fading edges, sparse subject, quiet asymmetry |
| Mysticism | ambiguous depth, halos, atmospheric abstraction, restrained celestial cues |
| Escape | serene landscape, no people, open horizon, soft atmospheric perspective |
| Impermanence | reflection, smoke, water, cloud, dissolving gradients, partial occlusion |

## Palette

Core reference colors from the supplied research:

| Color | Hex | Use |
|---|---|---|
| Misty Blue | `#B5C7EB` | tranquil primary atmospheric field |
| Lavender | `#E6E6FA` | dreamy secondary tint |
| Blush / Peach | `#F7E7CE` | warmth and tenderness |
| Pearl White | `#FEFEFE` | luminous base or text against dark accents |
| Deep Whisper | `#2D2D2D` | dark readable body text in the Lumen blueprint |

Default behavior: low saturation, gentle transitions, limited palette, minimal hard color opposition.

Do not assume every ethereal design must be pastel. A cooler, darker, or monochromatic ethereal system can work when atmosphere, material, and spaciousness carry the feeling.

## Composition

### Vast Field
Tiny subject + large atmospheric field. Strong for transcendence and solitude.

### Veiled Portrait
Human or object partially obscured by chiffon, mist, hair, reflected light, or translucent material.

### Edge Emergence
Large typography or imagery enters from a frame edge and is partially cropped.

### Atmospheric Corridor
A path, road, railway, architecture, horizon, or light trail creates depth while preserving openness.

### Floating Archive
Small captions, dates, labels, coordinates, fragments, and image details distributed through a large field.

### Light Aperture
One luminous opening, halo, beam, moon, or bright region provides the primary visual event.

### Open Editorial Grid
Asymmetric blocks with large quiet margins, refined serif type, and subtle photographic atmosphere.

## Negative Space

Negative space should function as:

- breath;
- silence;
- pause;
- distance;
- freedom;
- visual isolation;
- anticipation.

Avoid treating whitespace as merely "empty room."

## Typography

### Display
Use a refined high-contrast or transitional serif. Research examples include **Cormorant** and **EB Garamond Light**; the Lumen blueprint specifies **Cormorant Garamond Light**.

Typical behaviors:

- thin/light weight;
- large scale;
- generous tracking;
- quiet capitalization;
- intentional line breaks;
- partial cropping;
- low-density placement.

### Supporting UI / Metadata
Use a highly legible sans-serif. The Lumen blueprint uses **Inter Light**.

Keep metadata small but structurally clear. The contrast between delicate display type and practical supporting type is part of the language.

## Materials

| Material | Behavior |
|---|---|
| Chiffon | translucent, flowing, edge-softening |
| Silk | fine directional sheen and fluid folds |
| Gauze | porous, layered transparency |
| Vellum | milky diffusion and overlapping opacity |
| Frosted glass | blurred background with controlled panel boundary |
| Wet pigment | blooms, pooling, irregular density |
| Fine paper | tooth and restrained print grain |
| Smoke | dissolving boundaries and transient form |
| Water reflection | unstable, mirrored light and impermanence |
| Clouds | soft scale, distance, atmospheric depth |

## Light

### Diffused Backlight
Light behind a subject or material; creates luminous edges and translucency.

### Window Haze
Large soft source through a window or curtain; creates quiet directional gradients.

### Pearl Bounce
Broad pale fill; low contrast while preserving three-dimensional form.

### Halo
Localized luminous region around or behind a focal element. Use sparingly.

### Blue Hour
Cool ambient field with one controlled pale highlight.

### Overcast Editorial
Very large soft source with minimal hard shadow and realistic surface response.

## Shadows + Depth

Prefer feathered shadows and subtle rim highlights.

A floating element can be separated using:

- soft shadow;
- thin border;
- pale edge light;
- slight opacity difference;
- background diffusion.

Avoid giving every object the same shadow; identical shadows flatten the atmosphere into a preset.

## Image Direction

Strong subjects include:

- blurred forests;
- mountains and open skies;
- translucent fabric;
- moon and stars;
- smoke;
- water reflection;
- clouds;
- flowers;
- serene architecture;
- empty landscapes;
- restrained soft-focus portraits.

For wellness and meditation contexts, empty landscapes and abstract scenes can communicate escape and serenity particularly well.

## Digital Ethereal

### Glassmorphism
Representative reference:

```css
.glass-card {
  background: rgba(255, 255, 255, 0.15);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
}
```

Use moderate blur, roughly 5–15px. Limit the number of simultaneous blurred layers. Prefer accents such as navigation, modals, and selected cards.

### Contrast
The supplied research cites WCAG 2.2 targets:

- 4.5:1 for normal text;
- 3:1 for large text.

Dynamic translucent backgrounds make contrast unstable. Use a semi-opaque overlay, stronger panel opacity, or another controlled text surface when necessary.

### Transparency Preferences
Provide solid/non-blurred fallbacks for users who request reduced transparency or when the browser/device cannot support the effect.

### Performance
Backdrop blur is computationally expensive. Avoid stacking or animating many blurred layers. Static pre-rendered blurred backgrounds can serve as fallbacks on constrained devices.

## Motion

Use:

- slow fades;
- gentle blur transitions;
- drifting parallax;
- subtle lifts;
- soft opacity transitions;
- breathing circles or expanding forms.

Reference timing from the Lumen blueprint:

- screen transition: 500ms;
- modal presentation: 350ms;
- micro-interaction: 200ms;
- ease around `cubic-bezier(0.25, 0.1, 0.25, 1.0)`.

These are reference values, not rigid laws. Maintain proportionality: high-attention transitions can be slower; small interaction feedback should remain responsive.

## Medium Recipes

### Spiritual / Cultural Poster
Vast atmospheric field + one symbolic or natural focal point + thin serif + date/location microtype + one luminous event.

### Fashion Editorial
Soft-focus portrait + real translucent textile + neutral or blush field + large serif title + edge crop + print-like finish.

### Wellness / Meditation UI
Open landscape or abstract field + restrained glass cards + strong body-text contrast + sparse navigation + calm motion + reduced-transparency fallback.

### Luxury Skincare
Pale mineral/cream palette + dew/water/botanical material + quiet serif packaging + natural diffused light + tactile surface.

### Ambient Music
Fog, reflection, nebula, distant silhouette, or light trail + sparse title + tiny metadata + large quiet field.

### Film Poster
One emotionally charged soft-focus subject + restrained title + sparse credits + subtle festival/editorial marks + atmospheric image treatment.

### Brand Identity
Wordmark + serif/sans pairing + spacing system + pale palette + tactile image treatment + repeatable symbol or line motif.

## Failure Modes

### Pastel Overload
Too many pale colors flatten hierarchy.
**Correction:** one dominant family, one supporting family, one controlled contrast anchor.

### Blur Everywhere
All edges become equally uncertain.
**Correction:** soft atmosphere around crisp anchors.

### Cheap Filter
Glow, grain, haze, and pastel are applied without structure.
**Correction:** establish composition and material cause first.

### Sweetness Without Depth
The work becomes cosmetic rather than transcendent.
**Correction:** introduce scale, silence, melancholy, impermanence, or a stronger conceptual image.

### Symbolic Cliché
Moons, stars, halos, and clouds are added merely to signal spirituality.
**Correction:** let light, material, scale, and ambiguity imply transcendence before adding iconography.

### Glass Fog
Too many translucent layers obscure hierarchy.
**Correction:** use glass only where it creates useful separation or interaction.

### Delicate but Unreadable
Thin serif or low-contrast text loses function.
**Correction:** retain delicate display type while using stronger supporting typography and controlled text surfaces.

### Generic Dreamcore
Visuals become uncanny, glitchy, nostalgic, or psychologically disturbing.
**Correction:** restore harmony, serenity, optical softness, and controlled naturalism.

### Soft Grunge Drift
Distress, tearing, or aggressive texture overwhelms delicacy.
**Correction:** use smooth gauze-like, paper-like, or optical texture instead.

## Quality Gate

A convincing Ethereal design should satisfy most of these:

1. The viewer perceives an emotional atmosphere before cataloging details.
2. Negative space actively creates breath or distance.
3. At least one decision implies weightlessness or transcendence.
4. At least one decision implies impermanence when relevant.
5. Light has a coherent source or optical logic.
6. Material softness has a believable cause.
7. Typography contributes to atmosphere without destroying hierarchy.
8. Functional text has a controlled contrast surface.
9. Glass/blur is selective rather than ubiquitous.
10. The result is recognizable as a considered visual language rather than "pastel + blur."
