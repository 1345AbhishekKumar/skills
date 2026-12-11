# Glossary — monochrome skill

Domain model for black-and-white image creation. Bold terms here anchor predictability.

## Predictability
Same process every run, not same output. This skill must take identical steps to map zones and choose luminance philosophy, even when final image varies.

## monochrome / luminance / zone / form / texture
Leading words for this skill. Already live in model's pretraining.

- **monochrome**: deliberate reduction to black and white, stripping color to reveal light and shadow
- **luminance**: perceived brightness calculated from RGB, e.g. 0.2*r + 0.7*g + 0.1*b, core of grayscale translation
- **zone**: tonal value on 0-X scale from pure black no detail to pure white no detail, Zone V is middle gray, tool for pre-visualization
- **form**: shape and structure emphasized when color removed, figure-ground separation
- **texture**: surface detail revealed by tonal variation, roughness of stone, weave of fabric

## Model-Invoked
This skill keeps description field so agent fires autonomously when user wants black and white, monochrome, grayscale, bw, desaturate, zone system, daguerreotype, platinum print. Pays context load for discoverability.

## User-Invoked
If description stripped, only human typing name can fire. Zero context load, but pays cognitive load. Use only if human must judge.

## Description
Machine-readable trigger, one line, front-loaded with leading word monochrome, one trigger per branch, includes reach clause for other skills needing monochrome reference.

## Context Pointer
Reference that names out-of-context material and encodes when to reach it. Description -> SKILL.md, SKILL.md -> REFERENCE.md. Wording decides reliability. Must be sharp.

## Context Load / Cognitive Load
Context Load is token cost of always-loaded description. Cognitive Load is what human must remember for user-invoked skills. Trade carefully.

## Information Hierarchy
Ranks how immediately agent needs material: Steps primary, in-file Reference secondary, disclosed Reference behind pointer tertiary. Keep top legible.

## Steps
Ordered actions with checkable completion criterion. This skill has five steps, each ends on done condition agent can verify.

## Reference / External Reference
Material consulted on demand. In-file reference used every branch, disclosed reference used only some branches. Historical tables live in REFERENCE.md as external reference.

## Progressive Disclosure
Move what only some branches need out of SKILL.md into REFERENCE.md, so top stays tight. Licensed by branching.

## Branch
Distinct path: Generate new monochrome image vs Convert existing to monochrome. Also ancestry branches: daguerreotype, calotype, gelatin-silver, platinum-palladium, pigment-inkjet, toning.

## Completion Criterion
Condition that tells agent step is done. Must be checkable and exhaustive: branch classified, zone map written, method chosen with parameters, image exists monochrome, D-max evaluated.

## Legwork
Work agent does within a step: reading source image, analyzing histogram, mapping subjects to zones, choosing channel weights. Raised by demanding criterion.

## Sprawl / Duplication / Sediment / No-Op / Negation
Failure modes.

- **Sprawl**: SKILL.md too long even if all live. Cure by disclosing to REFERENCE.md
- **Duplication**: same meaning in two places inflates ladder. Keep single source of truth
- **Sediment**: stale layers accumulate. Prune triggers not firing
- **No-Op**: line model already obeys. Test does it change behaviour vs default
- **Negation**: steering by prohibition names elephant. Prompt positive: say what to do, not what not to do

## D-max / D-logE / Toe / Shoulder
- **D-max**: maximum density, depth of blacks
- **D-logE**: characteristic curve plotting exposure vs density, defines film stock response
- **Toe**: shadow portion of curve, gentle toe soft shadows
- **Shoulder**: highlight portion, roll-off controls highlight detail

## Toning
Chemical or digital shift of monochrome hue and permanence: selenium warmer blacks increased D-max stable, gold cooler bluer blacks, sepia warm brown sulfide.

## Fiber-Based / Resin-Coated
Print substrates. FB cotton rag porous, silver embedded, rich three-dimensional, velvety blacks, labor-intensive. RC polyethylene barrier, fast processing, smoother, lower cost.
