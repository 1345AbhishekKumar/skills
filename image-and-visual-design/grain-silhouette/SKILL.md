---
name: grain-silhouette
description: Generate a platform-agnostic image-generation prompt in a fixed cinematic aesthetic — a near-solid black silhouette subject, heavy uniform analog film grain, and a vertical white-to-burnt-orange-to-black gradient, in a Western/frontier visual language (cowboy hats, revolvers, riders, birds of prey, horses). Use whenever the user wants a new image "in this style," references an example already seen in the conversation ("another one like the horse image," "make one of these"), or gives any subject — text only, or text plus a reference image — and wants a ready-to-paste prompt back. Trigger even without the words "grain" or "silhouette" if the request is clearly for this treatment.
---

# Grain Silhouette

## What this produces

One output: a fully-written, platform-agnostic image-generation prompt — plain descriptive prose, no bracket syntax, no platform flags — that reproduces the fixed aesthetic below regardless of subject. If the user names a target platform (Midjourney, SDXL/Flux, GPT-Image) in the same turn, append platform-specific parameters as a short P.S. after the core prompt. Otherwise the core prompt stands alone.

## Fixed style DNA — do not deviate

This aesthetic is locked, derived from four reference images. Every prompt carries all seven rules, varied only in wording:

1. **Format**: vertical 3:4 portrait frame.
2. **Silhouette rendering**: subject is a near-solid black silhouette, backlit, no internal detail — describe shape and edge, never texture or feature.
3. **Gradient field**: background moves through three stops — paper-white/off-white at the top, a burnt orange-red midtone, charcoal-black at the base or a lower corner. State this explicitly every time.
4. **Grain**: uniform, heavy analog film grain across the *entire* frame — no clean area, including the whitest zone.
5. **Selective focus**: exactly one small anchor point rendered sharp (a weapon's muzzle, an animal's leading edge); everything else soft-edged or motion-blurred, dissolving into the grain rather than holding a hard outline.
6. **Palette discipline**: desaturated except the single red/orange gradient band — no other hues anywhere.
7. **Genre register**: Western/frontier iconography — gunfighters, riders, horses, birds of prey, wide-brimmed hats, dust — cinematic and tense, not whimsical or bright.

## Workflow

**Text-only subject** — apply all seven rules to the subject directly. Don't ask the user to restate the style; it's baked in.

**Subject + a new reference image** — treat the upload as compositional reference only (pose, framing, what's where). Extract subject/pose information from it; discard anything that conflicts with the locked style DNA (color, clean focus, wrong aspect ratio).

**Off-genre subjects** (rule 7 doesn't fit, e.g. underwater or urban subjects) — apply rules 1–6, drop rule 7's framing, and say in one line that the Western mood will read differently for this subject.

## Writing the prompt

One dense paragraph, 60–120 words, in this order: subject + pose/action → the three-stop gradient → grain → focus point + blur behavior → mood/genre words. Flowing prose, not a keyword list. No camera-brand jargon, no `--ar`, no weighted brackets in the core prompt.

**Example**
Input: "a wolf howling at the moon"
Output: A wolf's silhouette stands rendered as a near-solid black shape, head tilted back mid-howl, rim-lit against the sky with no visible fur detail — just the pure edge of its form. The frame is a vertical gradient: paper-white at the top dissolving into a burnt orange-red band through the middle, deepening to charcoal black across the lower third. Heavy, uniform analog film grain covers every part of the image, even the whitest sky. The wolf's raised muzzle is the single sharp focal point; the rest of the body softens and blurs into the grain, as if caught mid-motion in dust or fading light. Cinematic, tense, minimal — a Western-frontier mood rather than a nature photograph.

## Troubleshooting

If a result comes back "too colorful" or "too clean," the fault is almost always under-specified rule 4 (grain) or rule 6 (palette) — restate those two harder before touching anything else.
