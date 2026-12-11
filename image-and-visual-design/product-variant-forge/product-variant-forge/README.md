# product-variant-forge — README

## What this does
Turns one product photo + one flex description into 10 tight variants, then locks your favorite style and propagates it to other sides.

Example input:
- Product: sneaker image (white/red)
- Flex: "a boy wearing it and doing flexing and stunt"

Flow:
1. **anchor** ingest → identity tokens locked
2. **variant** forge 10 briefs (divergent axes)
3. **tight loop** render 10 → ask "which do you like?"
4. **lock** selection → DNA frozen
5. **propagate** to side/back/top/detail with same DNA

## Install
Copy folder `product-variant-forge/` into your skills directory. It is model-invoked, so it auto-triggers when you say:
- "create similar images of this sneaker"
- "10 variants of this shirt with flex poses"
- "product showcase variants"

## Files
- SKILL.md — steps + completion criteria (primary tier)
- GLOSSARY.md — leading words (anchor, flex, variant, lock, propagate)
- VARIANT-AXES.md — divergence matrix (disclosed behind pointer)
- PROMPT-BLUEPRINT.md — prompt construction + verification (single source of truth)

## Why this follows writing-great-skills
- **Predictability**: same process every run, not same output
- **Leading words**: anchor/flex/variant/lock/propagate replace fuzzy sentences
- **Information hierarchy**: steps in SKILL.md, reference behind pointers
- **Completion criteria**: checkable (3-5 tokens listed, 10 briefs enumerated, 10 images rendered)
- **Progressive disclosure**: axes and templates disclosed, not bloating top
- **No sprawl / no sediment**: no "be creative" no-ops, no duplicated meanings
- **Positive steering**: says what to keep, not "don't change"
- **Sequence split via stop**: Step 3 stops after render to avoid premature completion into propagate

## Test it now
Upload a sneaker image and say: "boy wearing and flexing and stunt — give me 10 variants". I'll run the skill live.
