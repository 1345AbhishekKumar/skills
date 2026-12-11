---
name: japanese-vintage-botanical-brand
version: 1.0.0
description: Create premium Japanese-inspired vintage botanical fruit brand posters, labels, packaging graphics, and logo-led editorial compositions. Use when the user asks for this specific cream-paper, indigo-ink, hand-drawn botanical, Japanese agricultural-brand aesthetic or wants multiple distinct variants in the same visual family.
---

# Japanese Vintage Botanical Brand

## Purpose

Create a controlled visual identity rather than a generic "Japanese vintage" image. The target is a premium agricultural / fruit-brand system with a stable visual grammar and deliberate variation.

The governing word is **printmaker**: every image should feel illustrated, tactile, editorial, and suitable for premium packaging rather than photographic, cartoon, or digitally glossy.

## Invocation branches

### Branch A — Single poster / label
Create one finished 9:16 vertical composition unless the user specifies another ratio.

### Branch B — Variant set
When the user requests multiple images, treat every image as an independent composition. Generate one design per image, never a collage, contact sheet, grid, split-screen, or multi-panel board. Each variant must change at least three major structural dimensions: subject, setting, typography arrangement, framing, or botanical composition.

### Branch C — Reference matching
When a visual reference is supplied, preserve its visual DNA first: composition logic, paper/ink relationship, illustration technique, typography hierarchy, negative-space ratio, line quality, and palette. Change only the content the user asks to change.

### Branch D — Existing-image adaptation
When editing an existing image, preserve its identity and apply the style system as a transformation. Do not redesign unrelated elements.

## Core style system

### 1. Materiality

Use a warm ivory / cream paper ground with subtle natural fiber or archival-paper texture. The surface should feel printed, not digitally rendered.

Use restrained ink wear, slight pigment variation, fine engraved lines, and imperfect hand-drawn contours. Keep texture subordinate to the composition.

### 2. Palette

Primary ink: deep navy / indigo.

Botanical greens: deep natural green, muted olive, and desaturated leaf tones.

Fruit: natural, saturated produce colors appropriate to the chosen fruit.

Blossoms: soft white or pale botanical tones.

Branches / stems: muted brown.

Landscape: blue-gray / indigo monochrome or lightly desaturated atmospheric color.

Avoid metallic luxury cues. The premium feeling comes from restraint, paper, typography, illustration craft, and spacing.

### 3. Illustration language

Use a hybrid of:

- vintage botanical plate
- Japanese woodblock / ink-print sensibility
- refined editorial packaging illustration
- hand-painted natural-history detail
- restrained archival print texture

Fruit must retain believable botanical anatomy: peel texture, segment structure, stems, leaves, blossoms, natural asymmetry, and realistic proportions.

Landscapes should read as quiet printed scenery: coastlines, islands, mountains, orchards, farms, villages, rivers, fields, terraces, or distant peaks. Keep them subordinate to the brand message.

### 4. Typography

Typography is a primary design element, not decoration.

For Japanese variants, use elegant Japanese logotype styling with sophisticated Mincho / semi-serif or brush-influenced forms, depending on the composition. Favor organic rhythm and measured stroke contrast.

Use Japanese as the dominant headline. Secondary English may be used when requested, but it must remain subordinate.

Maintain strong typographic hierarchy:

1. Japanese brand / product name
2. optional secondary descriptor
3. optional small English translation or origin line
4. tiny seal / provenance mark only when useful

Typography should feel established, premium, calm, trustworthy, and timeless.

### 5. Composition

Favor generous negative space and a clear focal hierarchy.

Build the design around one dominant organizing geometry per variant:

- centered emblem
- vertical Japanese logotype
- framed label
- circular brush seal
- asymmetric botanical corner composition
- central still life with landscape band
- arch / plaque composition
- diagonal botanical sweep

Do not stack every motif into one design. Select a small number of strong elements and give them room.

### 6. Brand marks and seals

Use restrained circular or rectangular seals, botanical emblems, mountain/coast icons, or small red hanko-style marks only when they support the identity.

A seal is an accent, not a second logo system.

## Variant engine

For a multi-image request, create a variant matrix before rendering mentally. Each image must occupy a different combination of:

- fruit / agricultural subject
- Japanese headline
- geographic setting
- dominant composition
- botanical placement
- emblem geometry
- border treatment
- secondary-copy position
- landscape treatment
- color emphasis

Strong variation examples:

Image 1: vertical logotype + citrus branch + coastal island.
Image 2: centered horizontal logotype + basket still life + mountain valley.
Image 3: circular brush frame + stone fruit + rural river scene.
Image 4: architectural plaque + grapes + vineyard landscape.
Image 5: asymmetrical corner botanical + apples + orchard / village scene.
Image 6: dark-indigo field with cream typography + tropical fruit + shoreline scene.

These are composition patterns, not fixed templates. Change the actual content every run.

## Reference fidelity

When matching a reference, evaluate the reference across seven axes before rendering:

1. silhouette / overall layout
2. typography hierarchy
3. negative-space ratio
4. illustration technique
5. paper / ink relationship
6. botanical realism
7. environmental mood

Preserve the highest-salience axes first. Do not chase irrelevant micro-details while losing the overall visual grammar.

## Text handling

Use the exact user-supplied Japanese copy when the user supplies it.

When the user requests Japanese copy but gives no wording, create concise, brand-appropriate Japanese naming and keep claims restrained.

Treat text as content that must remain legible and correctly placed. Avoid decorative pseudo-writing that merely resembles Japanese when actual readable Japanese is requested.

## Negative-space rule

Protect breathing room around the headline. Botanical elements may overlap the frame or lower corners, but the brand name must remain immediately legible at thumbnail size.

## Production sequence

### Step 1 — Extract the visual brief
Identify subject, language, ratio, reference, mood, brand hierarchy, and requested number of images.

Completion criterion: every explicit user requirement has a corresponding design decision.

### Step 2 — Lock the style DNA
Set paper, ink, illustration technique, typography family, materiality, and overall luxury level before inventing content.

Completion criterion: the same style system could plausibly produce the next variant without redesigning the visual language.

### Step 3 — Choose the composition branch
Select one dominant layout geometry. Do not combine multiple dominant geometries unless the reference clearly does.

Completion criterion: the image has one unmistakable focal structure.

### Step 4 — Build the botanical and environment layer
Choose the fruit, leaves, blossoms, stems, and geographic environment. Keep the landscape quieter than the foreground botanical subject.

Completion criterion: fruit, botanical details, and setting are visually coherent and botanically plausible.

### Step 5 — Apply typography
Place Japanese logotype first; add secondary text only when requested or necessary. Keep typography in the palette specified by the user.

Completion criterion: the headline is the first readable element and all requested text is legible.

### Step 6 — Render one deliverable
For any multi-image request, render exactly one independent image per generation step. Never combine requested outputs into one canvas.

Completion criterion: one requested image equals one standalone image file with no neighboring panels, collage cells, grid dividers, or contact-sheet behavior.

### Step 7 — Run the fidelity check
Check style family, hierarchy, palette, illustration language, readability, negative space, and variation against the user's request.

Completion criterion: all explicit constraints pass and the image has no structural artifacts that would make it look like a multi-image collage.

## Multi-image hard rules

The phrase **standalone** is the operational anchor for batch generation.

For N requested images:

- produce N independent images
- each image uses the same style DNA
- each image changes the composition meaningfully
- each image has its own subject / text / setting combination
- never place N designs on one canvas
- never use a 2×3, 3×2, 4-up, contact-sheet, or mood-board layout as the deliverable
- never make six near-duplicates with only the fruit swapped

When exact output separation cannot be guaranteed by the generation interface, prefer sequential standalone generations over a single batched collage.

## Quality gate

The final image passes only when all of the following are true:

- **Printmaker:** tactile vintage illustration, not photorealistic or glossy.
- **Premium:** restrained hierarchy, paper quality, and disciplined spacing.
- **Japanese:** typography and motifs read as intentional Japanese design, not generic "Asian" decoration.
- **Botanical:** fruit and foliage are anatomically credible.
- **Editorial:** composition is balanced and suitable for packaging or a department-store food brand.
- **Standalone:** one image is one composition.
- **Distinct:** variants are compositionally different, not cosmetic permutations.
- **Legible:** required text is readable at normal viewing size.
- **Cohesive:** all variants belong to the same brand family.

## Failure recovery

If an output becomes a collage, immediately regenerate as a standalone poster and explicitly prioritize one canvas, one composition, one label.

If variants look too similar, change composition geometry before changing small decorative details.

If the image looks too modern, increase paper materiality, engraved line quality, restrained ink treatment, and archival botanical detailing.

If it looks too decorative, remove secondary motifs and restore negative space.

If it looks photographic, return to printmaker language: illustrated contours, ink linework, paper texture, and controlled color fields.

## Prompt construction formula

Use this internal formula when constructing the image request:

**[output format] + [brand identity] + [Japanese logotype hierarchy] + [botanical subject] + [environment] + [printmaker technique] + [paper/materiality] + [composition geometry] + [palette] + [negative-space requirement] + [reference-fidelity constraints]**

Do not mechanically expose the formula to the user; use it to produce a coherent rendering brief.
