# Ian Xiaohei Illustrations

> Transform judgments, processes, states, and metaphors in articles into white-background, hand-drawn, absurd yet clean in-text illustrations.
>
> 16:9 Landscape | Xiaohei IP | Pure White Hand-Drawn | Sparse Red/Orange/Blue Annotations | Codex Skill

---

## What is this repository

Ian Xiaohei Illustrations is a Codex Skill designed to guide AI Agents in generating in-text illustrations for articles, posts, blogs, Notion docs, and methodology content.

It is not a generic illustration prompt, nor is it a PPT infographic template. Its core goal is: first understand the cognitive anchors in the article, and then turn one of the judgments, processes, structures, states, or metaphors into a memorable 16:9 hand-drawn explanatory illustration.

The default visual IP is "Xiaohei" (Little Black): a solid-black, white-dot-eyed, thin-legged, blank-expression little character. Xiaohei is not a mascot, not a sticker, nor a decoration standing in the corner, but an absurd worker earnestly participating in the system's operation.

In short: **Make AI not just "add an image", but draw out a key cognitive action from the article.**

---

## Who is this for

Especially suitable for:

- People writing articles who need in-text illustrations and article visuals
- People creating knowledge-based content, methodology content, and AI workflow content
- People who want to turn abstract judgments into concrete metaphors
- People who want an illustration style that is lighter, quirkier, and has more personal recognition than PPT infographics
- People using Codex for content production who want to reliably reuse a set of visual language

Not suitable for:

- People looking for commercial illustrations, brand key visuals, or polished flat illustrations
- People looking for traditional PPT infographics, complex architecture diagrams, or flowcharts
- People looking for children's cartoons, cute IPs, or sticker/emoji styles
- People trying to cram large amounts of body text, long explanations, or entire course slides into a single image
- People who require strictly editable vector source files

---

## What does it produce

Default output:

- 16:9 landscape in-text illustrations
- A shot list of 4-8 images for an article
- The theme, core meaning, structure type, Xiaohei action, and annotation suggestions for each image
- Final PNG images, saved to the workspace's `assets/<article-slug>-illustrations/`

Default non-output:

- PPTX / PDF / Keynote
- SVG / HTML / Canvas editable graphics
- Commercial posters or cover key visuals
- Long-text infographics

---

## Visual Style

This skill defaults to Ian's "Xiaohei Absurd In-Text Illustration" style:

- Pure white background: no paper texture, beige, shadows, or gradients
- Black hand-drawn line art: thin lines, slightly wobbly
- Generous white space: main subject occupies only about 40%-60% of the canvas
- Sparse red, orange, and blue handwritten annotations
- One image expresses only one core action, structure, state, or metaphor
- Xiaohei must participate in the core action, not just serve as decoration
- Absurd, creative, and clean, but not childish or overly cute

---

## Example Previews

### Two Breakpoints

![Two Breakpoints](examples/images/01-two-breakpoints.png)

### Sort by Purpose

![Sort by Purpose](examples/images/02-sort-by-purpose.png)

### One Fish, Many Uses

![One Fish, Many Uses](examples/images/03-one-fish-many-uses.png)

### Handoff Path

![Handoff Path](examples/images/04-handoff-path.png)

### Information Well

![Information Well](examples/images/05-information-well.png)

### Idea Press

![Idea Press](examples/images/06-idea-press.png)

### Content Fermentation

![Content Fermentation](examples/images/07-content-fermentation.png)

### Trust Bridge

![Trust Bridge](examples/images/08-trust-bridge.png)

These images are style calibration samples, not composition templates. When using them, reinvent metaphors from the current article rather than copying objects and compositions from past cases.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/helloianneo/ian-xiaohei-illustrations.git
cd ian-xiaohei-illustrations
```

Copy the skill to the Codex skills directory:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R ./ian-xiaohei-illustrations "${CODEX_HOME:-$HOME/.codex}/skills/"
```

After installation, use it in Codex:

```text
Use $ian-xiaohei-illustrations to design and generate 5 Xiaohei absurd in-text illustrations for this article.
```

---

## How to Use

### Illustration Planning Only

```text
Use $ian-xiaohei-illustrations do not generate images yet.
Please analyze where the following article is worth illustrating and output a shot list of around 5 images.
For each image, specify: which paragraph it follows, theme, core meaning, structure type, what Xiaohei is doing, and suggested annotation keywords.

<paste article>
```

### Direct In-Text Illustration Generation

```text
Use $ian-xiaohei-illustrations to generate 4 Xiaohei absurd in-text illustrations for the article below.
Requirements: 16:9 landscape, pure white background, black hand-drawn line art, sparse red/orange/blue handwritten annotations.

<paste article>
```

### Generate an Image for a Single Concept

```text
Use $ian-xiaohei-illustrations to generate an in-text illustration for "Trust is not shouted out, but paved piece by piece with evidence".
The image should be absurd yet clean, and Xiaohei must perform the core action.
```

### Remove Title or Erroneous Text from an Image

```text
Use $ian-xiaohei-illustrations to help me edit this image: remove the "Flowchart" title from the top left corner, keeping everything else unchanged.
```

See more examples in [examples/prompts.md](examples/prompts.md).

---

## Workflow

The workflow for this skill is:

1. Read the article, Markdown, Notion content, screenshots, or user-provided topic
2. Extract core arguments, cognitive turning points, process structures, and paragraphs suitable for visualization
3. Output a shot list first: select only one cognitive anchor per image
4. Choose a structure type for each image: Workflow, System Component, Before/After Comparison, Character State, Conceptual Metaphor, Method Layering, Map Route, or Comic Strip
5. Reinvent a low-tech, absurd yet plausible physical metaphor
6. Let Xiaohei perform the core action
7. Call the image model separately for each image
8. Check against the QA checklist: white background, white space, Xiaohei action, annotations, non-PPT feel, no duplication of past cases
9. Save final PNGs and report their purposes and paths

---

## Directory Structure

```text
.
├── README.md
├── LICENSE
├── NOTICE.md
├── assets/
│   └── ian-wechat-qr.jpg
├── examples/
│   ├── images/
│   │   ├── 01-two-breakpoints.png
│   │   ├── 02-sort-by-purpose.png
│   │   └── ...
│   └── prompts.md
└── ian-xiaohei-illustrations/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── assets/
    │   └── examples/
    └── references/
        ├── style-dna.md
        ├── xiaohei-ip.md
        ├── composition-patterns.md
        ├── prompt-template.md
        └── qa-checklist.md
```

The subdirectory that actually needs to be installed into Codex is:

```text
ian-xiaohei-illustrations/
```

The README, LICENSE, NOTICE, and examples in the root directory are GitHub documentation.

---

## Important Notes

- Shorter text labels in the image are more stable.
- Each image only covers one core structure; do not turn the article into an instruction manual.
- Xiaohei must perform the core action; if removing Xiaohei leaves the image completely intact, Xiaohei is too decorative.
- Example images are only for calibrating line density, white space, color restraint, and Xiaohei's participation style; do not copy their compositions.
- AI image models may produce typos, hallucinated labels, style drift, or redundant titles; inspect after generation.
- If typos are severe, prioritize reducing label words and regenerating.

---

## Related Projects

- [Ian Handdrawn PPT](https://github.com/helloianneo/ian-handdrawn-ppt) — Skill for generating Chinese hand-drawn tech PPT-style page graphics
- [Awesome Claude Code Skills](https://github.com/helloianneo/awesome-claude-code-skills) — Curated collection of Claude Code Skills / Agents / Plugins
- [Obsidian + Claude AI Second Brain](https://github.com/helloianneo/obsidian-ai-second-brain) — Obsidian + Claude AI personal knowledge base setup guide

---

## About the Author

**Ian** — Product Designer / One-Person Company Practitioner / AI Builder

Building a one-person company with an AI team.

- GitHub: [helloianneo](https://github.com/helloianneo)
- X/Twitter: [@ianneo_ai](https://x.com/ianneo_ai)
- Website: [www.ianneo.xyz](https://www.ianneo.xyz)
- WeChat: `ianneoxyz`
- Email: hello.neoc@gmail.com

---

## Keep Exploring

This Xiaohei illustration skill is just a small tool in the personal production system I built using AI.

If you are also using AI for content, knowledge bases, workflows, or productization, feel free to visit my website: [www.ianneo.xyz](https://www.ianneo.xyz).

If you just want to observe first, follow my [X/Twitter](https://x.com/ianneo_ai).

To learn about the Indie Builders Club, add WeChat: `ianneoxyz` with the note "OPC".

<p>
  <img src="assets/ian-wechat-qr.jpg" alt="Ian WeChat QR Code" width="120">
</p>

If scanning the QR code is inconvenient, you can also search WeChat: `ianneoxyz`.

---

## License

MIT License. See [LICENSE](LICENSE).
