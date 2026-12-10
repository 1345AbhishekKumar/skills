---
name: saas-hero-prompt
description: Generate a premium, cinematic SaaS hero section prompt. Use when the user wants a "hero prompt", "landing page design prompt", "SaaS hero section prompt", or asks for a design brief that describes a specific aesthetic, layout, typography, motion, and CTA.
---

This skill generates a finished, ultra-premium hero‑section prompt — the kind that produces "really fucking awesome" designs. It uses a small set of aesthetic/layout archetypes and a fixed narrative structure, so the output always feels like the reference prompts. The generated prompt can be given directly to a design AI or developer.

## Steps

### 1. Gather core inputs
Ask the user for:
- **SaaS type** (e.g., productivity, creative suite, developer tool, analytics)
- **Core vibe** – one word or a short phrase (e.g., calm, playful, bold, premium, mysterious)

If the user offers only the SaaS type, infer the vibe from the domain (productivity → calm/clarity, creative → playful/expressive, devtools → dark/precise) and ask for confirmation.  
**Completion criterion:** You hold a confirmed SaaS type and a one‑word/mood description.

### 2. Select the aesthetic‑layout pair
Map the vibe to one of the pre‑defined archetypes below. If the vibe is ambiguous, present a short choice to the user (e.g., "Do you want a calm‑professional ‘Structured Clarity’ or a playful ‘Vivid Canvas’?").  
**Completion criterion:** An archetype name is chosen, and you have its canvas/colour/texture values ready.

### 3. Assemble the prompt
Build the final prompt using the following template, filling in every bracketed placeholder with precise, concrete values that match the chosen archetype and the user’s SaaS type. The style must be vivid and technically specific — all hex codes, pixel values, easing curves, and exact phrasing. Do not skip any section.

```
Generate an ultra-premium, cinematic web design for a [SaaS type] hero section, operating under a dominant ‘[Archetype Name]’ aesthetic. The canvas is [background description with hex code and metaphor]. The layout follows a ‘[Layout Archetype]’ archetype: [visual description of element placement, tension, void pockets]. Typographic collision is purposeful: the primary headline [display face specs: type family, size, weight, colour, letter‑spacing, variable‑weight trick if any], while supporting metadata and labels [functional mono specs: size, tracking, colour, subtle treatment like 0.5px letterpress]. Material depth comes from [texture details: glass overlays, grain, luminous rules, ambient occlusion shadows, rim lights]. Scroll and hover trigger [motion description: parallax model, easing curves, overshoot, timing]. The main CTA is a [shape, fill/colour, size, icon behaviour, hover sequence, idle animation].
```

After the base prompt, ask the user: *“Should I append the universal taste‑level refinement pass?”* If yes, proceed to step 4; otherwise, output the prompt as the final deliverable.  
**Completion criterion:** A complete, filled‑out base prompt is presented, and the user has seen the refinement offer.

### 4. Append the refinement pass (optional)
If the user agrees, add the following text exactly, preserving the six categories and all numeric precision. The refinement pass does not alter the core aesthetic; it only deepens the polish.

```
Take the existing SaaS hero section design and refine it with the following universal, taste-level improvements. Do not change the core aesthetic, color palette, typography families, or layout archetype. Instead, enhance every detail toward a world‑class, award‑winning execution.

1. Breathing Room & Spatial Tension
   - Increase negative space by precisely 12–18%. Push floating elements slightly further toward the edges, creating a pronounced gallery‑like void that amplifies the focal message.
   - Enforce an 80px invisible quiet zone around the primary headline and CTA — no interactive element enters that space.

2. Typography Refinement
   - Fine‑tune headline tracking optically: tighten display sizes by ‑2 to ‑5 units, open micro‑labels by +10 to +20.
   - Add a single‑word or two‑word accent span in a contrasting weight or 15% tint of a secondary brand color.
   - Apply a 0.5px letterpress inset shadow or glow to all micro‑labels and functional text.

3. Material Depth & Tactility
   - Layer an ultra‑subtle ambient occlusion shadow (1px blur, 2% opacity black) behind the main floating card/hero visual.
   - Add a conditional 0.5px rim light on key UI elements that catches the edge on scroll.
   - Refine or introduce a 3‑5% organic paper/digital micro‑texture on the background void only; keep interface elements crisp.

4. Motion & Micro‑interaction Choreography
   - Staggered entrance on load: headline fades + slides up 12px over 0.6s (cubic‑bezier 0.22, 0.61, 0.36, 1), label follows 0.15s later, CTA 0.3s later — no overshoot.
   - Real‑time cursor parallax on hero visual: 3–5px displacement with a clamped low‑pass filter for smoothness.
   - CTA hover: first a soft 6% background luminosity shift (0.2s), then icon micropivot or arrow extension after 0.25s.

5. Conversion Magnetism
   - Idle CTA glow: barely‑noticeable 2% opacity breathing on a 3‑second cycle.
   - Ghosted shortcut hint (e.g., “⌘K” or “→”) at the far‑right edge of the button, fading in on first hover and disappearing after 1.5s.
   - Ensure CTA visual weight = 1.2–1.5× secondary navigation elements (measured by area × contrast).

6. Adaptive Polish
   - Simulate appearance at 1440px viewport with perfect proportional scaling; no loss of deliberate negative space.
   - Verify WCAG AA contrast ratios (≥4.5:1 for micro‑labels), subtly adjusting shades while preserving the cool, premium tonality.

Output the fully refined hero section description, preserving the original structure and descriptive vividness, but now tuned to a level of precision and tactile luxury that wins Awwwards and sets a new benchmark for its category.
```

**Completion criterion:** The complete prompt (base + refinement) is output, or the user confirms the final version.

## Reference: Aesthetic & Layout Archetypes

Use these exact archetype definitions; never invent new ones unless the user specifically requests a custom name and description.

| Archetype Name | Canvas | Texture & Depth | Typical Layout |
|----------------|--------|------------------|----------------|
| Structured Clarity | Cool‑gray void (#F5F5F7) like a softly lit drafting table | 5% grainless frosted glass, 0.5px luminous rules | Weighted Centrifuge (right‑weighted floating cards, deliberate left void) |
| Vivid Canvas | Off‑white gallery (#FAFAF8) with 5% opacity surrealist gradient bleeds (magenta, solar yellow, electric blue) | 12% heavy canvas grain, 1.5px liquid‑neon dual‑coloured borders | Chaos Lattice (asymmetrical joyful rebellion, silent white pocket top‑left) |
| Dark Observatory | Deep space navy/black (#0B0B10) with faint star‑field particle shimmer | Fine 2% noise, thin 0.5px white luminous rules, subtle rim lights | Anchor + Orbit (massive hero visual anchored one side, text block opposite) |
| Organic Luxe | Warm cream (#FDFBF7) with soft radial glows from the corners | 5% handmade paper texture, ambient occlusion shadows, soft drop shadows | Asymmetric Floating Grid (elements in a loose, balanced scatter) |
