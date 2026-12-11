# GLOSSARY.md — Ultra-Clean Skill Domain Model

## Predictability
Root virtue. Same process every run, not same output. This skill predictably produces ultra-clean atelier photos by using same 7 blocks.

## Leading Words
- **ultra-clean**: 8K, crisp tonal rendering, seamless neutral, softbox-controlled, liquid drape readable, no illustration drift. Used in description and body to anchor invocation and execution.
- **atelier**: quiet luxury, designer-level color relationships, controlled contrast, calm dignified mood. Recruits editorial priors.

## Completion Criterion
- Checkable: can agent tell done from not-done? Example: "contains shoes visible token"
- Exhaustive: "every modified garment accounted for" not "produce list"

## Legwork
Digging within a step: reading attached images, scanning prior palette. Driven by demanding criterion.

## Post-Completion Steps
Steps after current step. Hidden by splitting skill by sequence if they cause premature completion. This skill keeps verification last, so generation gets full legwork.

## Blacklist (hard guardrail only)
illustration, 3D render, anime, cartoon, CGI, plastic skin, over-saturated, busy background

## No-Op Test
Does line change behavior vs default? "Be high quality" is no-op. "Require softbox-controlled light and premium studio floor visible" passes.

## Negation
Avoid steering by prohibition. Use positive target: "photorealistic DSLR photograph" not just "don't make anime". Keep NOT tokens only as guardrail paired with positive.
