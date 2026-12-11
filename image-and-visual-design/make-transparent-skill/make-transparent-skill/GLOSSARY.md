# Glossary — make-transparent skill

Disclosed reference for SKILL.md. Each bold term is a lever on Predictability.

## Predictability
Same process every run, not same output. The root virtue.

## cutout
Leading word. Isolating a subject onto transparent alpha, RGBA PNG. Replaces longer phrases like "remove background, make transparent, isolate subject, PNG with alpha". Use it in description for invocation and repeat in body for execution anchoring.

## key color
Flat solid background chosen to be maximally distant from subject hues. Used to chroma-key. Default magenta #FF00FF. Alternatives: chroma green #00B140, chroma blue #0047BB, orange #FF7A00. Pick farthest from subject.

## chroma
Process of removing key color to create alpha. Bundled script subcommand `chroma`. Prone to `color_edge` failure on soft edges.

## mask
Binary image: subject white #FFFFFF solid fill, background black #000000, same framing as source. Used by `mask` subcommand for clean cut on hair/fur/feather when chroma fails.

## status
Printed by cutout.py to decide routing: `ok`, `color_edge`, `suspect_nothing_removed`, `suspect_all_removed`. Checkable completion criterion — can agent tell done from not-done?

## Branch
Distinct path through skill: text-to-image vs image-to-image, ok vs color_edge. Disclosure test: inline what every branch needs, push behind pointer what only some branches reach.

## Information Hierarchy
Ladder: Steps (primary, in SKILL.md) → Reference in-file → Reference disclosed (GLOSSARY.md, scripts/cutout.py). This skill is mostly steps, with definitions disclosed to keep top legible.

## Single Source of Truth
Each meaning lives in one place. cutout.py holds chroma/mask math, GLOSSARY holds definitions, SKILL.md holds steps. Avoid Duplication.

## Sprawl / Sediment / No-op / Negation / Duplication / Premature Completion
Failure modes from building-great-skills: sprawl = too long, sediment = stale layers, no-op = instruction model already does by default, negation = ban that names banned thing, duplication = same meaning twice, premature completion = ending step early due to visible post-completion steps.
