---
name: professional-motion-design
description: "motion — Use when user wants to design professional motion, craft animation direction, create micro-interactions, logo reveals, product motion, explainer motion, or wants to analyze motion references they like, build a motion system, define easing/timing tokens. Also when another skill needs motion language, staging hierarchy, or polish rules. Triggers: motion design, animation direction, motion references, motion board, style frame for motion."
---

# Professional Motion Design

A skill that wrangles taste into a deterministic system. It grills references to extract principles, writes them to motion.md as single source of truth, then grills intent and renders a style frame.

Leading words: **grill**, **motion**, **staging**, **ease**, **polish**

Context pointers:
- For definitions of bold terms, see GLOSSARY.md
- For foundational principles and token library, see PRINCIPLES.md
- For motion.md structure, see MOTION_TEMPLATE.md

## Steps

### Step 1: Gather references
Ask user for 3-5 motion references. Accept image, video link, Dribbble/Behance URL, or description. Collect one at a time. Explain you will grill each one.

Completion criterion: At least 3 references collected with source preserved, or user explicitly says stop. Every reference has an ID (R1, R2...).

### Step 2: Grill each reference one by one
For each R, run a grill interview. Ask only one reference at a time, wait for answer. Use PRINCIPLES.md interrogation cues.

Questions to cycle:
- What moment hooked you in first 300ms? (polish, color, staging)
- What do you feel about timing — fast vs slow, rhythm?
- What about ease — does it feel heavy, light, tight, gentle?
- What about staging — what moves first, what moves last, what guides your eye?
- What about mass & weight, anticipation, arcs, follow-through?
- What would you steal, what would you drop?

Log answers as raw taste notes linked to R ID.

Completion criterion: Every R ID has recorded notes covering at least Timing, Ease, Staging, Mass/Weight, and Polish detail, or user says "skip". No R left un-grilled.

### Step 3: Synthesize motion.md
Distill grilled notes into motion.md using MOTION_TEMPLATE.md structure. Translate taste into tokens:

- Duration tokens: e.g. 200ms micro, 400ms transition, 800ms reveal
- Ease tokens: e.g. gentle-out [cubic-bezier], tight-in-out
- Staging tokens: entry order, hierarchy rule, what moves together (Common Fate)
- Mass language: heavy/slow vs light/quick for abstract shapes
- Polish details: shadow lag, secondary settle, overlap
- Color/Typo motion: mood in 200-500ms, how type reveals

Write file motion.md to workspace root. Keep one authoritative meaning per token — single source of truth.

Completion criterion: motion.md exists, follows template, every R ID accounted for in References section, every token has a why tied to a grilled note.

### Step 4: Interview target motion intent
Ask what motion design user wants to make. Grill for purpose:

- Why is this moving? What user need does it serve?
- Audience, platform, format, length, constraints?
- Brand traits (balanced, bright, straightforward?) to translate to motion traits
- Story beats in order — what must be understood when?

Ask one question at a time. Build clarity before craft.

Completion criterion: Purpose, audience, platform, constraints, and sequential beats defined and written into motion.md under Intent.

### Step 5: Grill target with motion.md
Now grill the intended piece using motion.md as law. For each beat, ask:

- What is primary vs secondary motion? (staging)
- What ease and duration from motion.md applies?
- Where does anticipation, arc, follow-through show up?
- How does this stay tight — what does NOT move?
- What is the red moment — the frame where it reads instantly or fails?

Force tradeoff decisions. Update motion.md with Final Direction: entry order, easing choices, mass assignments, polish list.

Completion criterion: Every beat has ease, duration, staging order, and mass assigned, mapped to a token in motion.md or explicitly overridden with reason. Intent section marked complete.

### Step 6: Create the image — style frame
Using motion.md Final Direction + Intent, craft a tight image prompt for a professional style frame / motion board that embodies the system. The image must show: composition, typography, color mood, mass language, staging freeze-frame (not full scene description in words). Then call image generation.

Include in prompt: aspect ratio appropriate to platform, brand traits, and 1-2 key polish cues (e.g. "shadow lag, secondary settle").

Completion criterion: At least one image generated that matches motion.md Final Direction, and motion.md updated with Image Prompt and Style Frame Notes.

## Reference

### Anti-patterns to prevent
- Linear motion, everything moving at once, no hierarchy — amateur tells. Enforce staging order.
- Weak static design compensated by motion — motion enhances good design, cannot salvage weak silhouette/contrast. Call it out.
- Decorative motion without purpose — ask "why is this moving?" every beat.

### Co-location rule
Keep definition, rule, and caveat for a concept under one heading in GLOSSARY.md, not scattered.
