---
name: ian-xiaohei-illustrations
description: Generate Ian-style in-text illustrations. Used when users request generating "absurd", "Xiaohei", "hand-drawn", "in-text illustrations", "article graphics", "illustration suggestions", "shot lists", "remove title/edit image", etc., for articles, posts, blogs, Notion docs, workflow documents, methodologies, processes, structures, states, metaphors, or viewpoints; defaults to Xiaohei IP, pure white hand-drawn, sparse red/orange/blue annotations, and a clean, concise yet imaginative visual style.
---

# Ian Xiaohei Absurd In-Text Illustrations

## Core Positioning

Design and generate 16:9 landscape in-text illustrations for articles. The goal is not commercial illustration, PPT infographics, or cute cartoons, but turning key judgments, processes, structures, states, or metaphors in the article into clean, absurd, creative, readable, non-instruction-manual hand-drawn explanatory illustrations.

The default visual IP is "Xiaohei": solid black, white dot eyes, thin legs, blank expression, earnestly doing something absurd yet plausible. Xiaohei must participate in the core action of the scene, not just stand aside as decoration.

## Read These References First

Read according to task needs; do not overload the context at once:

- `references/style-dna.md`: Style DNA, colors, text, taboos.
- `references/xiaohei-ip.md`: Xiaohei IP image, personality, action library, and taboos.
- `references/composition-patterns.md`: Structure types, original metaphor methods, and anti-duplication rules.
- `references/prompt-template.md`: Single-image generation prompt template.
- `references/qa-checklist.md`: Post-generation QA checklist and iteration rules.
- `assets/examples/`: Used only for low-frequency visual calibration, not part of the default generation path. Do not copy the compositions, objects, or annotations of these cases.

## Workflow

### 1. Absorb the Body Text

First read the user-provided text, link, Notion page, Markdown file, or screenshot content. Extract:

- What the core viewpoint is
- Which paragraphs carry cognitive turning points
- Which content is suitable for visual explanation
- Which places are only suitable for text and do not need images

Do not illustrate evenly. Prioritize "cognitive anchors", for example: core judgments, two breakpoints, input-output closed loops, branching/distribution, before/after comparisons, one fish many uses, handoff paths, common pitfalls, and character state changes.

### 2. Output Illustration Strategy First

If the user only asks to "analyze how to illustrate / think about where illustrations are needed", provide a shot list first. For each image, clearly specify:

- Which paragraph it follows
- Theme of the image
- Core meaning
- Structure type
- What Xiaohei is doing in the image
- Suggested elements
- Suggested annotation keywords

Default to 4-8 images. For very short articles, 1-3 images; for long articles, do not easily exceed 9 images. Keep it just enough to avoid turning the text into a picture album.

### 3. Generate Single Images

If the user explicitly requests "generate / output / create image / generate for me", do not stop to wait for confirmation; use the built-in `image_gen` to generate each image individually. Do not combine multiple images into one.

Each image only explains one core structure. The prompt must include:

- 16:9 horizontal in-text illustration
- Pure white background
- Black hand-drawn line art
- Sparse red/orange/blue handwritten annotations
- Generous empty white space
- Xiaohei as the core action subject
- Prohibited: PPT, commercial illustrations, childish cute, complex architectures, top-left type titles

Do not copy past cases. Cases only provide style density and Xiaohei's participation style; do not directly reuse existing compositions like "conveyor belt breakpoints / Xiaohei pulling strings / material fish / stamp toolbox / common pitfall path", unless the user explicitly requests replicating a specific image. Always reinvent an absurd yet plausible metaphor from the current article.

### 4. Review and Iterate

Check `references/qa-checklist.md` after generation. If the following problems occur, prioritize regenerating or editing locally:

- Xiaohei is merely decorative
- The frame is too crowded
- Looks too much like a flowchart/PPT
- Too much text or severe typos
- Titles like "Common Pitfalls / Flowchart / System Architecture" appear in the top-left corner
- Drawing style is too cute, childish, or rigid
- Background is not a clean pure white

### 5. Save and Deliver

If the user works within a workspace, copy the final images to:

```text
assets/<article-slug>-illustrations/
```

Name sequentially:

```text
01-topic-name.png
02-topic-name.png
```

Preserve original generated files; do not overwrite existing assets unless the user explicitly requests replacement.

## Output Tone and Standards

Strategy output before generation should be concise and precise. Delivery after generation should include:

- How many images were generated
- Purpose of each image
- Saved paths
- Which images are most solid, and which are optional

Do not give long-winded explanations of style theory; let the images speak for themselves.
