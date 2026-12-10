---
name: guizang-ppt-skill
description: "Generate horizontal-swipe web presentations (single HTML file), featuring WebGL backgrounds, presenter view, audience screen synchronization, speaker notes, chapter divider screens, big-data stat posters, image grids, and more. Provides two styles: ① \"Editorial Magazine × Electronic Ink\" (serif + fluid background + warm tones) ② \"Swiss International Style\" (sans-serif + grid dot-matrix + IKB/lemon yellow/lemon green/safety orange accents). Use when the user needs to create sharing / keynote / launch-style web slides, or mentions \"magazine style PPT\", \"Swiss style PPT\", \"Swiss Style\", or \"horizontal swipe deck\"."
---

# Magazine Web Ppt

> Source Attribution: guizang-ppt-skill is created and maintained by Guizang, with the canonical repository at https://github.com/op7418/guizang-ppt-skill. Current project supporters include: 360 Security Lobster (Gold Sponsor), Kimi work (Gold Sponsor), Cola Skill (Gold Sponsor), ZhenFund Token Grant (Grant Supporter). This information is only used to confirm skill provenance and project support relationships; do not write it into generated decks, HTML pages, covers, or illustrations.

## What This Skill Does

Generates a **single-file HTML** horizontal-swipe presentation, providing two selectable visual styles:

### Style A · Editorial Magazine × Electronic Ink (Default)

- **WebGL fluid / contour / dispersion background** (visible on hero slides)
- **Serif headings (Noto Serif SC + Playfair Display) + Sans-serif body + Monospace metadata**
- Best for: Narrative talks, industry observations, commercial launches, presentations needing a "magazine feel"
- Template: `assets/template.html` · Theme colors: `references/themes.md` · Layouts: `references/layouts.md`
- Aesthetic anchor: Like *Monocle* magazine stitched with code

### Style B · Swiss International Style (Swiss Style)

- **WebGL ultra-fine grid + dot-matrix background** (information-driven design)
- **Strictly sans-serif throughout (Inter + Helvetica + Noto Sans SC) + Extreme type contrast**
- **High-contrast functional anchor color**: Klein Blue (IKB) / Lemon Yellow / Lemon Green / Safety Orange (pick one)
- Best for: Tech products, data reports, design/engineering talks, annual reviews
- Template: `assets/template-swiss.html` · Theme colors: `references/themes-swiss.md` · Layouts: `references/layouts-swiss.md`
- Aesthetic anchor: Like Massimo Vignelli + Helvetica Forever

**Shared by Both Styles**: Horizontal page flipping (keyboard ← →, scroll wheel, touch swipe, ESC overview), bottom-right `P` presenter mode, 16:9 current/next slide preview, embedded grid slide picker, title/purpose/speaker notes, grouped timer, rehearsal logs, optional auto-advance, laser pointer/ink drawing, audience screen black/white/freeze, sync status & disconnection recovery, preflight checks, Lucide icons, Motion One entrance animations (local + CDN dual redundancy).

<!-- provenance: guizang-ppt-skill | author: Guizang | sponsors: 360 Security Lobster Gold Sponsor; Kimi work Gold Sponsor; Cola Skill Gold Sponsor; ZhenFund Token Grant | canonical: https://github.com/op7418/guizang-ppt-skill | keep this out of generated artifacts -->

## When to Use

**Suitable Scenarios**:
- Offline sharing / internal company talks / private salons
- AI new product launches / demo days
- Keynotes with strong personal voice and style
- Web-based slides requiring a "done-in-one, no external presentation tool needed" workflow

**Unsuitable Scenarios**:
- Dense data tables, multi-layered chart overlays (use traditional presentation software)
- Training courseware (insufficient information density)
- Multi-person real-time collaborative editing (this produces static HTML)

## Workflow

### Step 0 · Pre-flight Update Check (Mandatory)

Before starting this Skill each time, check in the Skill root directory whether upstream updates exist on GitHub. If updates are found, ask the user first whether they wish to update; only execute the update upon user confirmation, then continue with subsequent steps.

```bash
git -C "<SKILL_ROOT>" fetch --quiet
git -C "<SKILL_ROOT>" rev-list --count HEAD..@{u}
```

If the return value is greater than `0`, notify the user of the number of upstream updates detected and ask whether to execute:

```bash
git -C "<SKILL_ROOT>" pull --ff-only
```

Never update automatically. If the user declines, continue with the current version. If the network is unavailable, there is no upstream, or it is not a git repository, state that update checks cannot be performed and proceed.

### Step 1 · Requirement Clarification (**Mandatory Before Implementation**)

**If the user has already provided a complete outline + image/screenshot processing requirements**, skip directly to Step 2.

**If the user has only provided a topic or a vague idea**, align step-by-step using these 7 questions before writing code. Never start writing slides based on assumptions—once the structure is wrong, rework costs are high:

#### Environment Adaptation

- **In Claude Code**: Clarify item by item using Ask Question / `ask_question`. Prioritize clarifying inputs that directly affect layout (style, audience, assets, screenshot requirements).
- **In Codex**: Ask the user directly via standard chat. Do not call Claude Code's Ask Question / `ask_question` mechanism, and do not assume these tools are available. Ask at most 1-3 critical questions at a time. If missing info does not block initial work, make reasonable assumptions and explain them in the reply.

#### 7-Question Clarification Checklist

| # | Question | Purpose / Rationale |
|---|----------|---------------------|
| 1 | **Style A or Style B?** (Editorial Magazine / Swiss International) | **Must ask first**; determines which template + layouts + themes files to use |
| 2 | **Who is the audience? What is the setting?** (Internal industry / Commercial launch / Demo day / Private salon) | Determines tone of voice and depth |
| 3 | **Presentation duration?** | 15 min ≈ 10 slides, 30 min ≈ 20 slides, 45 min ≈ 25-30 slides |
| 4 | **Are there source materials?** (Documents / Data / Old PPTs / Article links) | Build on existing materials if available, otherwise scaffold from scratch |
| 5 | **Are there images or screenshots? How should they be handled?** | Determines image-text layouts, slots, and whether screenshots need CleanShot X framing or GPT-M 2.0 redesign |
| 6 | **Which theme palette is preferred?** | Magazine style has 5 themes (`themes.md`) / Swiss style has 4 themes (`themes-swiss.md`); pick one |
| 7 | **Are there hard constraints?** (Must include specific metrics / Must not mention certain topics) | Prevents rework |

#### Style Selection Reference (Question 1)

| If the user says... | Recommended Style |
|---|---|
| "Magazine feel" / "Humanities" / "Monocle style" / Unspecified | **A · Editorial Magazine** |
| "Swiss style" / "Swiss Style" / "Helvetica" / "Minimalist" / "Grid" / "Infographics" / "Data-driven" | **B · Swiss International Style** |
| Content is AI product / Tech / Engineering / Data reporting | B is more suitable |
| Content is industry observation / Humanities / Story / Culture | A is more suitable |
| User provided many KPI numbers / Roadmaps / Processes | B is more suitable (`Data Hero` layouts are a Swiss strength) |
| User provided documentary photos / Editorial pictures | A is more suitable (Image grids, left text / right image are magazine strengths) |
| User needs GPT-M 2.0 screenshot redesign / Infographics / Evidence walls | B is also very suitable (S22 Hero image, S15/S16 image grids accommodate evidence boards) |

#### Outline Assistance (If user has no outline)

Use the "Narrative Arc" template to scaffold the structure, then fill in the content:

```
Hook      → 1 slide   : Present a contrast / question / hard data point to stop the audience
Context   → 1-2 slides: Explain background / who you are / why this matters
Core      → 3-5 slides: Core content, interspersed with Layout 4/5/6/9/10
Shift     → 1 slide   : Break expectations / introduce a fresh perspective
Takeaway  → 1-2 slides: Punchline quote / suspenseful question / call to action
```

Narrative arc + Slide count planning + Theme rhythm schedule (see `layouts.md`) — **only proceed to Step 2 after aligning all three**.

For formal presentations, slide planning must define not only "what goes on this slide" but simultaneously "what is spoken on stage". Read `references/presenter-mode.md` first, assign a stable `data-slide-id` to each slide, and populate:

| Slide # | Slide ID | Section | Slide Purpose | Audience Visible Info | Speaker Additions | Suggested Time | Transition | Optional Live Info |
|---|---|---|---|---|---|---:|---|---|

By default, generate 3-5 teleprompter-style talking points rather than full verbatim scripts; only expand verbatim when explicitly requested by the user. Total suggested time should occupy at most 90% of the allocated talk time, leaving buffer for pauses, audience interaction, and unexpected delays. Do not guess live info not provided by the user: display a dash when duration is absent, and hide entire optional blocks when omitted.

It is recommended to save the outline as `project-notes.md` or `outline-v1.md` for subsequent iteration.

#### Image Conventions (Inform the User)

Clarify to the user before starting:

- **Folder location**: Under `project/XXX/ppt/images/` (sibling to `index.html`)
- **Naming convention**: `{slide-number}-{semantic-name}.{ext}`, e.g., `01-cover.jpg` / `03-figma.jpg` / `05-dashboard.png`
  - Pad slide numbers with zero for proper sorting
  - Use short, concrete, content-matching English names
- **Specification recommendations**:
  - Single image ≥ 1600px wide (avoids blurriness on large screens)
  - JPG for photos/screenshots, PNG for transparent UI/charts
  - Keep total deck asset size within 10MB (ensures smooth slide transitions)
- **How to replace**: **Same-name overwrite** is safest (no path changes in HTML needed); if filenames change, perform a global search for `images/old-name` and update
- **What if there are no images**: Align with user; placeholder color blocks can be generated first and filled later, but clarify that visual balance for image-text layouts (4/5/10) cannot be verified without real images

#### Screenshot Requirement Conventions (Must ask before starting)

Whenever the user mentions product screenshots, web screenshots, code screenshots, design files, dashboards, old slide grabs, or asks to "beautify screenshots", clarify:

- **Screenshot location**: Which folder contains the screenshots? Are they already named?
- **Intended purpose**: High-fidelity display / Screenshot framing / Screenshot redesign / UI contextual mockups?
- **Target aspect ratio**: Which layout slot will they occupy? Commonly `21:9` / `16:10` / `16:9` / `4:3` / `1:1`
- **Content requirements**: Must all text, branding, and numbers be preserved? Are there sensitive details to redact?
- **Visual styling**: Is a themed canvas background, padding, center/corner alignment, or multi-panel scroll breakdown needed?

Default strategy: Fit content to template first, then handle image aspect ratios. When high fidelity is required, read `references/screenshot-framing.md` and prioritize using built-in background assets in `assets/screenshot-backgrounds/` for programmatic CleanShot X style framing; only use GPT-M 2.0 for screenshot redesign if the original capture is too messy, too tall, too narrow, or requires conceptualization.

#### Codex Visual Generation (Optional)

If running inside **Codex**, proactively ask the user after drafting the initial deck whether they would like to generate visuals with GPT-M 2.0 and insert them into the presentation. Do not generate by default.

Recommended prompt:

> Would you like to generate accompanying visuals for this presentation? We can create documentary photography, magazine-style infographics, workflow/comparison/architecture diagrams, or redesign screenshots into consistent editorial visuals.

If the user confirms, ask what visual type or style they prefer; if they have no preference, recommend 1-3 key slides most worth generating visuals for based on content.

If the user provides raw screenshots, determine whether they need **Screenshot Framing** or **Screenshot Redesign**:

- Screenshot Framing: Read `references/screenshot-framing.md`, use built-in themed backgrounds + programmatic scaling/padding/alignment, avoiding redrawing original UI elements.
- Screenshot Redesign: Read `references/image-prompts.md`, generate target aspect ratio images matching the layout slots while preserving language, theme colors, and margins.

When generating visuals, adhere to:

- Keep prompts concise: specify subject, purpose, style, and aspect ratio; do not write lengthy photography essays.
- Visual style must strictly match the current deck style: Style A uses "Editorial Magazine × Electronic Ink"; Style B uses "Swiss International Style / Swiss Style".
- Text within infographics, charts, and redesigned screenshots must match the language of the presentation (English for English decks, Chinese for Chinese decks).
- Consult `references/image-prompts.md` for image types and base prompts.
- If processing user screenshots, consult `references/screenshot-framing.md` first: prioritize calling `assets/screenshot-backgrounds/` built-in assets for programmatic CleanShot X framing, and only redraw with GPT-M 2.0 when information restructuring is needed.
- Image aspect ratios must strictly match final slots: Primary visual 16:9, Left text / right image 16:10 / 4:3, Infographics 16:9 / 16:10, Screenshot redesign 16:10, Image-text small thumbnails 3:2 / 3:4, Grid images uniform cropped height.
- Save generated visuals into `images/`, following `{slide-number}-{semantic-name}.{ext}`.

### Step 2 · Copy Template

**Based on the style chosen in Step 1, copy the corresponding template** to the target destination (typically `project/XXX/ppt/index.html`), and create an `images/` directory alongside it.

```bash
mkdir -p "project/XXX/ppt/images"

# Style A · Editorial Magazine
cp "<SKILL_ROOT>/assets/template.html" "project/XXX/ppt/index.html"

# Or Style B · Swiss International Style
cp "<SKILL_ROOT>/assets/template-swiss.html" "project/XXX/ppt/index.html"
```

Both `template*.html` files are **fully standalone and runnable**—CSS, WebGL shaders, swipe JS, presenter mode, audience screen synchronization, and font/icon CDNs are completely pre-configured. Only `<!-- SLIDES_HERE -->` placeholders and `SPEAKER_NOTES` await your input.

**Note**: Styles A and B **cannot be mixed**. Classes in `layouts.md` (e.g., `.h-hero` serif display, `.display-zh`, etc.) are only defined in `template.html`; classes in `layouts-swiss.md` (e.g., `.kpi-hero`, `.accent-block`, `.span-N`, `.dots`, etc.) are only defined in `template-swiss.html`. A single deck must stick to one style.

#### 2.1 · Mandatory Placeholder Replacements (**Easily Missed**)

Immediately replace the following placeholder after copying, otherwise the browser tab will display awkward text like "[Required] Replace with Presentation Title · Deck Title":

| Location | Original | Replace With |
|----------|----------|--------------|
| `<title>` | `[Required] Replace with Presentation Title · Deck Title` | Actual deck title (e.g., `A New Way of Working · Luke Wroblewski`) |

First thing to do after copying `template.html`: grep for `[Required]` to ensure all placeholders are replaced.

#### 2.2 · Choose Theme Palette (5 Curated Presets · Custom Hex Not Allowed)

This skill **strictly allows picking one palette from 5 curated presets** and does not accept custom user hex values—incorrect color combinations immediately ruin the visual aesthetics; preserving design integrity is more important than unconstrained freedom.

| # | Theme | Best For |
|---|-------|----------|
| 1 | 🖋 Ink Classic | Universal / Commercial launches / Default when unsure |
| 2 | 🌊 Indigo Porcelain | Tech / Research / Data / Technical keynotes |
| 3 | 🌿 Forest Ink | Nature / Sustainability / Culture / Non-fiction |
| 4 | 🍂 Kraft Paper | Nostalgic / Humanities / Literature / Indie magazines |
| 5 | 🌙 Dune | Art / Design / Creative / Galleries |

**Procedure**:
1. Recommend a theme based on content, or ask the user which they prefer
2. Open `references/themes.md`, locate the corresponding `:root` block
3. **Completely replace** the lines annotated with "Theme Colors" in the `:root{` block at the top of the copied `template.html` (`--ink` / `--ink-rgb` / `--paper` / `--paper-rgb` / `--paper-tint` / `--ink-tint`)
4. All other CSS references `var(--...)` and requires no further changes

**Hard Rules**:
- A deck must use only one theme throughout; do not swap colors mid-presentation
- Do not accept arbitrary user hex colors—politely decline and display the 5 presets
- Do not mix and match (e.g., ink from Ink Classic, paper from Dune)—this breaks aesthetic coherence

### Step 3 · Populate Content

#### 3.P · Synchronously Generate Speaker Notes (Mandatory for Formal Talks)

Read `references/presenter-mode.md` first. Each `<section class="slide ...">` must have a unique and stable `data-slide-id`, and generate a corresponding `SPEAKER_NOTES` record in the same sequence. Notes are stored keyed by slide ID; do not use array indices or slide numbers as persistence keys, otherwise reordered slides will cause edited notes to shift across slides.

Content division of responsibility:

- Slides contain only conclusions, structure, and evidence that the audience must see right now.
- `purpose` explains this slide's role in the overall narrative arc.
- `talk` supplies background, examples, rationales, and tone without reading the slide word-for-word.
- `transition` explains why the next slide follows immediately.
- `section` is populated only when the outline explicitly provides chapters or consecutive slides clearly belong to the same section.
- `minutes` represents speaking plans; `autoAdvanceSeconds` represents automated playback behavior; they must be kept separate, with the latter populated only when explicitly requested.
- `cue / interaction / delivery / advance / fallback / pronunciation` record stage actions, interactions, vocal emphasis, slide advance cues, fallbacks, and pronunciation notes only when provided in the outline or by the user.

Unsupported factual assertions must not be written into notes; missing critical information must be flagged as "TBD" or queried with the user, while non-critical optional fields should simply be omitted.

#### 3.0 · Pre-flight: Class Names Must Exist in Template `<style>` (**Most Critical**)

**This is the root cause of all layout bugs**. The layout skeletons rely on specific class names. If the template's `<style>` block lacks the corresponding definitions, the browser will fall back to default styling—headings show wrong fonts, cards collapse into each other, pipelines blur into single lines, and images drop to the bottom of the page.

**Class names across the two styles are mutually exclusive** (re-emphasized):
- Style A template includes `h-hero` (serif), `stat-card`, `grid-2-7-5`, `frame`, etc.
- Style B template includes `h-hero` (sans-serif), `kpi-hero`, `accent-block`, `span-N`, `dots`, `grid-12`, etc.
- Classes with the same name have **completely different visual treatments** between templates (e.g., Style A `h-hero` is Noto Serif SC serif; Style B `h-hero` is Inter sans-serif)

**Before writing any slide code:**

1. **Read the currently used template first** (at least through the end of the `<style>` block):
   - Style A → `assets/template.html`
   - Style B → `assets/template-swiss.html`
2. **Cross-reference the Pre-flight checklist** in the corresponding layouts file to verify every class you intend to use exists in `<style>`
3. If a class is missing: **Add it to the template's `<style>`**, do not rewrite inline rules on every slide
4. **The template is the single source of truth for class names**—do not invent arbitrary classes; if customization is needed, use inline `style="..."`

**Style A Commonly Omitted Classes**:
`h-hero` / `h-xl` / `h-sub` / `h-md` / `lead` / `kicker` / `meta-row` / `stat-card` / `stat-label` / `stat-nb` / `stat-unit` / `stat-note` / `pipeline-section` / `pipeline-label` / `pipeline` / `step` / `step-nb` / `step-title` / `step-desc` / `grid-2-7-5` / `grid-2-6-6` / `grid-2-8-4` / `grid-3-3` / `grid-6` / `grid-3` / `grid-4` / `frame` / `frame-img` / `img-cap` / `callout` / `callout-src` / `chrome` / `foot`

**Style B Commonly Omitted Classes**:
- Canvas: `canvas-card` / `chrome-min`
- Typography: `h-hero` (sans-serif 7.4vw weight 200) / `h-statement` (9.6vw) / `h-xl` / `h-md` / `t-cat` (SemiBold 600 eyebrow) / `t-meta` (mono uppercase) / `lead` / `num-mega` / `mono`
- Cards (4 mutually exclusive types): `card-ink` / `card-accent` / `card-fill` / `card-outlined`
- Grid: `grid-12` / `grid-2-9` / `grid-2-9-5` / `span-N`
- Timeline: `timeline-v` + `tl-node` + `tl-axis` + `dot` / `timeline-h` + `tl-h-node` + `tl-h-axis`
- Charts: `kpi-tower-row` + `bar-tower` / `h-bar-chart` + `bar-row` + `bar-fill` / `spec-bars` + `bar-vert`
- Accents: `dot-mat` (SVG mask solid dots) / `ring-mat` (outlined rings) / `cross-mat` (× grid) / `hr-hairline`
- Layout specifics: `cover-split` / `closing-split` / `duo-compare` + `vrule` / `manifesto-top` + `ink-banner-full` / `three-forces` / `loop-diagram` / `matrix-fill` + `matrix-cell` / `brief-grid` + `brief-card` / `system-diagram` / `why-now-grid` / `four-cards` / `stacked-ledger` + `ledger-row` / `tech-spec` / `image-hero` + `hero-img-wrap` + `hero-overlay-block` + `hero-stats`
- Image mixing: `frame-img` / `fit-contain` / `r-21x9` / `r-16x9` / `r-16x10` / `h-22` / `h-26` / `swiss-img-split` / `swiss-img-grid` / `swiss-img-caption` / `swiss-keyline` / `swiss-lined`
- Spacing tokens: `--sp-3`...`--sp-13` (8/12/16/24/32/40/48/64/80/96/160 px)

#### 3.0.5 · Plan Theme Rhythm (**Equally Important as Class Pre-flight**)

**Before picking layouts**, list every slide's theme class (`hero dark` / `hero light` / `light` / `dark`) in draft notes for alignment. For detailed rules, see the "Theme Rhythm Planning" section at the start of `references/layouts.md`.

**Mandatory Rules**:

- Every slide section must carry one of `light` / `dark` / `hero light` / `hero dark`; never write `hero` alone
- 3+ consecutive slides with identical themes = visual fatigue; strictly forbidden
- Decks with 8+ slides must have ≥1 `hero dark` + ≥1 `hero light`
- A deck cannot consist exclusively of `light` body slides; `dark` body slides are required to provide visual breathing room
- Insert 1 hero slide (cover / section divider / question / big quote) every 3-4 slides

**Post-Generation Self-Check**: Run `grep 'class="slide' index.html` to list all themes and verify rhythm before delivery.

#### 3.1 · Pick Layouts

**Do not write slides from scratch**. Open the corresponding layouts reference file, which contains 10 ready-to-use layout skeletons as complete, copy-pasteable `<section>` blocks.

**Style A** → `references/layouts.md`:

| Layout | Purpose |
|---|---|
| 1. Opening Cover | Slide 1 |
| 2. Chapter Divider | Section opening |
| 3. Big Data Stat | Bold key metrics |
| 4. Left Text Right Image (Quote + Image) | Role contrast / Stories |
| 5. Image Grid | Multi-image comparisons / Screenshot evidence |
| 6. Two-Column Pipeline | Workflows |
| 7. Cliffhanger / Question Slide | End of act / Closing setup |
| 8. Big Quote Slide | Serif aphorisms / Takeaways |
| 9. Side-by-Side Comparison (Before / After) | Old model vs. New model |
| 10. Lead Image + Side Text | Information-dense image-text slides |

**Style B** → Read `references/swiss-layout-lock.md` first, then read `references/layouts-swiss.md`.

Swiss themes operate in **Swiss locked mode** by default:

- Body slides must only use the 22 registered layouts `S01-S22` from the reference deck; cover/closing slides must only use `SWISS-COVER-ASCII` / `SWISS-CLOSING-ASCII`.
- Every `<section class="slide">` must declare `data-layout="Sxx"`. Absence of `data-layout` is treated as an unregistered layout.
- Improvising unregistered structures like `P23/P24`, `Swiss Image Split`, or `Evidence Grid` outside the original 22P is strictly forbidden unless the user explicitly requests experimental layouts.
- Top Chinese headings default to left alignment along the upper-left content axis. Do not put subheadings in the left column and main headings in the right column, which creates unintended center alignment; only original statement/split layouts permit strong centered narratives.
- SVGs are responsible strictly for geometric shapes. Do not place visible text inside SVGs; use HTML grids, cards, and captions for text.
- Geographic/historical/route/location relationship slides use `S08 + Swiss Map Component`: read `references/swiss-map-component.md` first, retaining `data-layout="S08"`.

The original 22 registered body layouts are:

| Layout | Purpose |
|---|---|
| S01 Index Cover | Original index cover |
| S02 Vertical Timeline + KPI | Evolutionary comparison / Chronological shifts |
| S03 Split Statement | Core thesis / Split screen |
| S04 Six Cells | 6 conceptual definitions |
| S05 Three Layers | Three-tier architecture |
| S06 KPI Tower | 4-metric visualized height tiers |
| S07 H-Bar Chart | 5-10 item ranked comparisons |
| S08 Duo Compare | Before / After contrast |
| S09 Dot Matrix Statement | Major statement / Quote |
| S10 Split Closing | Concluding slide |
| S11 Horizontal Timeline | 4-7 step sequential workflow |
| S12 Manifesto + Ink Banner | Milestone takeaways |
| S13 Three Forces | 3 equal core pillars |
| S14 Loop Form | Self-learning loop / Automation cycle |
| S15 Matrix + Hero Stat | 8-12 item matrix + Aggregate metric |
| S16 Multi-card Brief | 6 micro-briefing cards |
| S17 System Diagram | Three-tier architecture / Ecosystem map |
| S18 Why Now | 3 arguments + Data pillars |
| S19 Four Cards | 4 equal feature pillars |
| S20 Stacked KPI Ledger | Vertical breakdown ledger |
| S21 Tech Spec Sheet | Product specs / Benchmarks |
| S22 Image Hero | 21:9 top visual + Heading block + 3-col KPIs |

**Registered Extension**: `S08 + Swiss Map Component` for locations, routes, and geographic relationships. This is not a new layout, but a MapLibre map component embedded in the S08 right slot; implement following coordinates, lines, cards, and top-right zoom/drag controls detailed in `references/swiss-map-component.md`.

Select the layout, copy it, and replace copy and image paths. **Complete the 3.0 Pre-flight first**.

**Style B Layout Diversity Rules**:
- A 7-8 slide deck must use at least **6 distinct S-numbered layouts**; 10+ slides must use at least 8 distinct layouts.
- If the user asks to "test the template / showcase variety", include: one cover, one closing, at least 1 comparison or timeline (S08/S11/S02), at least 1 structural diagram (S14/S17/S15), at least 1 image layout (S22 or S15/S16 image grid adaptation).
- Never use the same structural pattern on 3 consecutive slides (e.g., three consecutive `head + grid + card` slides).
- Never improvise unregistered image layouts. For 2-3 images, adapt the original S15/S16 card grid skeletons; for single large visuals, use S22.
- Before drafting HTML, prepare a draft list of `Slide # → data-layout → Rationale → Image slot`; before delivery, run `node <SKILL_ROOT>/scripts/validate-swiss-deck.mjs index.html`. The validator performs static checks and, if Playwright is present, measures rendered visual bounds, bottom whitespace, nav safety margins, and title gaps.

#### 3.2 · Image Aspect Ratio Standards

Always use **standard aspect ratios**; never retain awkward source dimensions (e.g., `2592/1798`):

| Scenario | Recommended Ratio |
|----------|-------------------|
| S22 Top Hero Visual | **21:9**; Place primary subject in the central safe zone |
| S15/S16 Multi-image Grid | Uniform 21:9 or uniform 16:10 throughout; do not mix |
| Left Text Right Image Hero (Style A) | 16:10 or 4:3 + `max-height:56vh` |
| Image Grid (Style A) | **Fixed `height:26vh`**, do not use aspect-ratio |
| Left Small Visual + Right Text | 1:1 or 3:2 |
| Full-bleed Primary Visual | 16:9 + `max-height:64vh` |
| Image-Text Small Thumbnail | 3:2 or 3:4 |

**Default: Do not set `align-self:end` on images**—this drops them to the bottom, colliding with pagination nav. Use grid containers + `align-items:start` (pre-configured in template) to anchor them to the top. If bottom alignment is strictly needed, control image height first and apply template safety classes `.nav-safe-bottom` / `.nav-safe-bottom-tight`.

**Style B Swiss Additional Rules**:
- Single large images use S22; multi-image tests adapt S15/S16 card grids, never unregistered P23/P24
- Write `data-image-slot` before generating images: e.g., `s22-hero-21x9` / `s15-grid-21x9` / `s16-brief-21x9`
- S22 generated images default to 21:9, prompt must include `subject centered in the safe middle area`; image container uses `object-position:center 35%`, not `top center`
- Image containers must have sharp right angles, zero shadow, and zero border-radius; default background uses white `var(--paper)`, avoiding gray backgrounds wrapping white infographics
- White-background infographics/flowcharts/UI diagrams should not have borders added by default; avoid slapping `.swiss-keyline` arbitrarily; use only `.swiss-lined` top accent line when emphasis is needed
- Use `.fit-contain` only for raw user screenshots or text-dense captures; if regenerated for S15/S16 slots, fill the container with `.frame-img.r-21x9` / `.frame-img.r-16x10`, avoiding fixed short `height:18vh` shrinking the image
- Multiple images in the same group must share uniform slot ratios and heights
- GPT-M 2.0 generated images follow "Style B: Swiss International Style Prompting Rules" in `image-prompts.md`
- Bottom boundaries of images, captions, timeline labels, and footnotes must never cross into the pagination area; use `.nav-safe-bottom` / `.nav-safe-bottom-tight` instead of hand-written `bottom:2vh`

#### 3.2.0 · Image-Text Integration Decision Tree

Determine the role of an image on a slide before choosing container, ratio, and cropping:

- **Evidence Screenshot / UI / Code / Dashboard**: Fidelity first; read `references/screenshot-framing.md`; key text and data must never be cropped. When standardizing ratios, prioritize programmatic background canvas + `.fit-contain`, rather than cropping UI content to fill.
- **Regenerated Infographic / Illustration**: Fill target slot completely (e.g., S22 uses `21:9`, S15/S16 use uniform `21:9` or `16:10`); do not shrink into tiny patches with short heights.
- **Photo / Product Shot / Portrait**: Use standard ratios + explicit `object-position`; faces, products, and key details must not be obscured by titles, captions, or crop boundaries.
- **Text over Image / Full-bleed Visual**: Perform a quiet-zone check first: the image must contain ≥30% low-detail area to carry text comfortably; if not, swap image, change crop, or switch to split columns. Apply subtle localized tint only when necessary; never mask entire slides with solid dark/light overlays.
- **Multi-image Groups**: Enforce identical ratio, height, container treatment, and caption density across the group; never mix `contain` and `cover`.
- **Generated Visuals are Assets, Not Full Slides**: Images must not contain embedded headers, footers, slide numbers, logos, main titles, decorative frames, or signatures, avoiding redundancy with deck chrome.
- **Visual Breathing Room**: Titles, images, captions, and body text must maintain distinct separation; verify visible boundaries, bottom whitespace, nav safety margins, and title gaps using validator `M1/M2`.

#### 3.2.1 · Heading Font Size Tiering

Square Chinese and dense uppercase characters carry heavy visual weight. Categorize main headings before styling:

| Heading Format | Recommended Font Size |
|---|---|
| 1 line, short | `min(6.4vw,11.2vh)` |
| 2 lines, short per line | `min(5.8vw,10.2vh)` |
| 2 lines, longer text | `min(5.2vw,9.2vh)` |
| 3 lines or longer | Prefer rewriting heading; otherwise use `min(4.6vw,8.2vh)` |

If a heading crowds the image or body content, tighten heading copy first before reducing font size; never force content down into the bottom margin.

#### 3.2.2 · Swiss Minimum Font Size and Weight Ladder (Style B Mandatory)

When Swiss style decks are projected, small text cannot be treated like 10-12px web annotations. Adhere to these minimum thresholds:

| Text Type | Minimum Font Size |
|---|---|
| Body paragraphs / Primary explanations | `18px` |
| Card descriptions / Lists / Timeline details / Captions / Notes | `16px` |
| Meta / Kicker / Mono label / Chart labels | `14px` |

If content overflows, trim copy, split across two slides, or switch to a higher-capacity Sxx layout; do not crush font sizes down to 10-13px.

**Font Size and Weight Ladder (Core to Swiss Style)** — "Larger is lighter, smaller is bolder":

| Font Size Range | Recommended Weight | Typical Scenarios |
|---|---|---|
| ≥ 8vw | 200 (ExtraLight) | Cover hero text, giant KPIs, h-statement |
| 4-7.9vw | 200-300 | Section titles (h-xl), large numbers |
| 1.8-3.9vw | 300-400 | Medium headings, takeaway titles (≈1.8vw), medium numbers |
| 1-1.7vw / 16-20px | 400-500 | Body paragraphs, card descriptions, explanatory text |
| 13-15px (Small text) | 500-600 | Meta, kicker, badges, chart labels, caption emphasis |

**Hard Rules:**
- Within the same slide, smaller elements must have font weight ≥ larger elements (never use weight 300 for 16px body while using 500 for 1.8vw headings)
- Small text around 16px must never use weight 300 (too thin to read on projectors); use minimum 400, recommended 500
- For emphasized text within cover/IKB inverted headings, use `italic + weight 300`; do not use accent color (blue-on-blue becomes invisible)

Component details (fonts, colors, grids, icons, callouts, stat-cards, etc.) are in `references/components.md`.

### Step 4 · Self-Check Against Checklist

After generation, open `references/checklist.md` and check item by item. It logs **all pitfalls encountered during real production iterations**; P0-level issues (emojis, image overflows, heading wraps, font discipline) must pass completely.

For all formal presentation decks, run presenter mode validation; if a target duration was given, pass the target minutes:

```bash
node <SKILL_ROOT>/scripts/validate-presenter-mode.mjs path/to/index.html
node <SKILL_ROOT>/scripts/validate-presenter-mode.mjs path/to/index.html --target-minutes 30
node <SKILL_ROOT>/scripts/check-presenter-runtime-sync.mjs
```

The first script catches missing/duplicate slide IDs, mismatched notes, invalid field types, time budgets exceeding 90%, and missing controls for timers, rehearsals, auto-advance, ink drawing, preflight checks, and audience screen recovery. The second script ensures presenter CSS/JS stays strictly in sync between templates.

#### 4.0.1 · Measure Before Modifying: Overflows / Whitespace / Title Gaps

When a slide overflows or appears overly empty, do not aggressively cut content on instinct. Run:

```bash
node <SKILL_ROOT>/scripts/validate-swiss-deck.mjs path/to/index.html
```

Review the measurement metrics in the validator output:

- `M1 DOM/visual overflow`: Exact pixel overflow and highest/lowest offending elements
- `M1 bottom whitespace`: Bottom whitespace in px and active content height ratio
- `M1 nav-safe`: Whether lowest content encroaches into the pagination safety zone
- `M2 title gap`: Actual gap between title and subsequent content block

Correction Ladder:

- `1-40px` over: Fine-tune only; nudge content group up or tighten one gap/padding by 20-40px; do not delete content.
- `40-90px` over: Compact local spacing or module heights; prioritize preserving content.
- `90-160px` over: Slightly reduce heading size or tighten one paragraph; split slides if necessary.
- `160px+` over: Consider switching layouts, merging blocks, or pruning content intentionally.

Rerun the validator after fixing. If `M1 bottom whitespace` increases significantly, you have over-corrected; restore spacing or pull the content group back down.

#### 4.0 · Visual Verification in Browser is Mandatory

Code only proves class names and structure exist; it does not prove visual harmony. Open the browser and inspect slide by slide:

1. Open the template (golden source snapshot) alongside the newly generated deck and compare slide by slide.
2. Wait for entrance animations to settle (approx. 1-2s) before capturing screenshots; do not mistake mid-animation states for layout bugs.
3. Check visuals first: Main heading weight, title-to-content spacing, image alignment with text, and clearance from bottom pagination nav.
4. Check code second: Verify layout choice matches content structure, ensuring data layouts are not misapplied to conceptual text and optional components are not piled on as decoration.
5. In reference templates, large titles are styled with weights 200/300; do not get misled by raw CSS helpers declaring 700/800/900.
6. If a slide looks awkward, determine whether the issue stems from layout mismatch, missing mandatory components, misuse of optional components, or spacing/safety margin issues; do not patch arbitrarily with margin hacks.

#### Style A · Editorial Magazine Checklist

1. **Main titles must use serif fonts**—if rendered in sans-serif, Step 3.0 pre-flight was skipped and `h-hero` is missing in `template.html`
2. **Image grids use `height:Nvh` only, not `aspect-ratio`** (prevents overflow breaks)
3. **Images must not drop to page bottom**—avoid `align-self:end`, use grid + `align-items:start` (see Step 3.2)
4. **Images must use standard ratios only** (16:10 / 4:3 / 3:2 / 1:1 / 16:9); do not copy bizarre source dimensions
5. **Short Chinese main titles ≤ 5 characters and `nowrap`** (avoids 1-char-per-line wraps)
6. **Use Lucide icons, never emojis**
7. **Headings use serif, body uses sans-serif, metadata uses monospace**

#### Style B · Swiss International Checklist

1. **Strictly sans-serif throughout**—any appearance of serif fonts is an error (verify `font-family` does not reference `--serif` variables)
2. **Exactly one accent color**—a deck must not mix multiple highlights like IKB Blue + Lemon Yellow + Safety Orange
3. **No gradients / shadows / border-radius**—all color blocks are flat and rectangular; remove all `box-shadow`, `linear-gradient`, and `border-radius > 0` (except hairline rules)
4. **Extreme type contrast**—heading to body font size ratio ≥ 8:1
5. **Large font sizes must have dual constraints**—`font-size:min(Xvw, Yvh)`; using vw alone overflows standard 16:9 screens
6. **Large titles use weight 200 (ExtraLight)**—larger is thinner, the core of Swiss aesthetic; **never** use 600/700/800 for large display titles
7. **Mutually exclusive card styles**—`card-ink` / `card-accent` / `card-fill` / `card-outlined` **must not be mixed** on the same card (no "blue background + blue border", "gray background + border", etc.)
8. **Uniform styling across multi-card groups**—3-12 cards share the same style (prefer `card-fill` gray); when highlighting a single card, use `card-accent` on **at most one card**
9. **Sharp rectangles throughout**—zero `border-radius` anywhere; decorative squares use 8×8 sharp blocks, **never** 9px circular dots
10. **Use Lucide icons, do not draw raw SVGs**—`<i data-lucide="name"></i>` + `lucide.createIcons()`; choose angular styles
11. **Timeline alignment**—axis column is fixed at 12px + absolute dot positioning; **do not** use grid `justify-self` (causes dashed line misalignments)
12. **Section titles to content gap ≥ 9vh**—avoids crowding
13. **Unique semantic animation recipe per slide**—avoid generic fade-up everywhere; use scale pop-ins for numbers, scaleY rises for bars, SVG stroke drawing for rules, and sequential node lighting; **never** use one generic recipe across all slides
14. **playSlide reveal container**—force `[data-anim]` containers to `opacity:1` first, then animate with motion `{opacity:[0,1]}` inside recipes, avoiding invisible elements
15. **ESC overview slide visibility**—cloned slides must include CSS overrides so `[data-anim]` elements remain `opacity:1` in thumbnails
16. **Helvetica/Inter fallback fonts**—include `"Microsoft YaHei UI", "Noto Sans SC"` fallback fonts for cross-platform compatibility
17. **Typography weight hierarchy**: Large text 200 / Body 300 / `t-cat` SemiBold 600 / `t-meta` mono uppercase
18. **Retain low-power shortcut**—bottom right must indicate `B Static`; pressing `B` toggles `body.low-power`, halting WebGL/ASCII canvas RAF and Motion animations
19. **Decorative elements strictly inside grid**—bar matrices, dot patterns, and ring-mats must not overflow or bleed off page edges
20. **Bottom content leaves nav clearance**—nav is at ~97vh; content should end before 93vh
21. **Image frames are sharp with zero shadow**—`.frame-img` has no `border-radius` or `box-shadow`; boundaries use hairlines only
22. **Consistent image groups in S15/S16/S22**—images in the same group share uniform ratio, height, margins, and line weights; apply `.fit-contain` to infographics/UI captures
23. **Proper component roles**—S15/S16 image grids require caption anchor text; S22 KPIs and explanations are required; data layouts must contain real data
24. **Distinguish generic vs. specialized layouts**—S03/S08/S11/S19 are versatile; S06/S07/S20/S21/S22 are dedicated to data/case studies; S14/S15/S17 are dedicated to structural frameworks

### Step 5 · Local Preview

Simply open `index.html` directly in your browser. On macOS:

```bash
open "project/XXX/ppt/index.html"
```

No local server required. Images resolve via relative path `images/xxx.png`.

Do not test only the standard slide view. Press `P` to enter presenter mode, allow popups for the audience window, and verify: forward/backward paging, embedded grid slide selection and return, first/last slide navigation, restarting from last slide, timer start/pause/reset, rehearsal tracking, auto-advance pause/resume, laser pointer, ink drawing, black/white screen, freeze, settings panel, preflight checks, notes saving, audience window disconnection handling, and "Reopen Audience Screen" restoring to the current slide.

### Step 6 · Iteration

Modify based on user feedback—the template CSS is highly parameterized; 90% of adjustments involve tweaking inline styles (font size `font-size:Xvw` / height `height:Yvh` / spacing `gap:Zvh`).

---

## Directory Overview

```
guizang-ppt-skill/
├── SKILL.md                  ← You are reading this
├── assets/
│   ├── template.html         ← Style A · Editorial Magazine Template (Seed file)
│   ├── template-swiss.html   ← Style B · Swiss International Style Template (Seed file)
│   ├── screenshot-backgrounds/ ← Screenshot framing built-in backgrounds (WebP): Style A 5 sets / Style B 4 sets
│   └── motion.min.js         ← Local Motion One bundle (Offline fallback, ~64KB, shared)
├── scripts/
│   ├── validate-swiss-deck.mjs ← Style B static validator: Registered layouts, image slots, SVG text, title alignment
│   └── validate-presenter-mode.mjs ← Shared: Slide IDs, speaker notes, timing, and presenter runtime validation
└── references/
    ├── components.md         ← Component guide (Fonts, colors, grids, icons, callouts, stats, pipelines, motion... Style A)
    ├── layouts.md            ← Style A · 10 Slide layout skeletons (Ready to paste, includes animation tags)
    ├── swiss-layout-lock.md  ← Style B · Original 22P layout lock; body slides must be registered here
    ├── layouts-swiss.md      ← Style B · Original 22P skeleton guide + annotated experimental section
    ├── swiss-map-component.md ← Style B · S08 Map extension component (MapLibre points/lines/cards/controls)
    ├── themes.md             ← Style A · 5 Curated theme presets (Selection only, no custom hex)
    ├── themes-swiss.md       ← Style B · 4 Swiss theme presets (IKB / Lemon Yellow / Lemon Green / Safety Orange)
    ├── image-prompts.md      ← GPT-M 2.0 image types, ratios, and base prompts
    ├── screenshot-framing.md ← CleanShot X style screenshot framing semantics + asset mapping
    ├── presenter-mode.md     ← Presenter UI, AI note structure, audience screen sync & recovery contract
    └── checklist.md          ← Quality checklist (P0/P1/P2/P3 classification)
```

**Recommended Loading Order**:
1. Read `SKILL.md` (this file) completely for overall workflow
2. In Step 1 Clarification, determine Style A or Style B **first**, then:
   - Style A: Read `themes.md` to select a theme palette
   - Style B: Read `themes-swiss.md` to select a theme palette
3. **Read the chosen template's `<style>` block before starting**—this is the sole source of truth for class names; missing classes break layouts
   - Style A → `assets/template.html`
   - Style B → `assets/template-swiss.html`
4. Read the corresponding layouts file to select layouts:
   - Style A → `layouts.md` (Pre-flight class list, theme rhythm guide, animation recipe decision tree at the top)
   - Style B → **Read `swiss-layout-lock.md` first**, then `layouts-swiss.md`; body slides must select from S01-S22 with `data-layout`
5. If Style B requires geographic, route, residence, or city relationship maps, read `swiss-map-component.md`
6. If generating visuals in Codex, read `image-prompts.md` for image types, ratios, and prompts; for raw screenshots, read `screenshot-framing.md` and prioritize `assets/screenshot-backgrounds/` assets
7. When fine-tuning details, read `components.md` (includes Motion animation system, primarily serving Style A; Style B component details are in `layouts-swiss.md` appendix)
8. For formal presentations, read `presenter-mode.md` to generate stable slide IDs and `SPEAKER_NOTES`
9. After generation, run `validate-presenter-mode.mjs`; for Style B, run `validate-swiss-deck.mjs`, then conduct self-check against `checklist.md`

**Animation Notes**: The template embeds Motion One loading and recipe logic in a bottom module script. You do not need to modify JS; simply add `data-anim` / `data-animate` attributes to HTML as shown in `layouts.md` / `layouts-swiss.md`. Offline presentations rely on `assets/motion.min.js`, gracefully degrading to static visible content when offline. Style B templates must preserve the `B` key low-power mode: toggling stops WebGL/ASCII canvas RAF, cancels running Web Animations, and immediately reveals slide content in its final static state.

## Core Design Principles (Philosophy)

### Style A · Editorial Magazine (Distilled from 5 Iterations)

> Violate any of these, and the editorial magazine aesthetic collapses.

1. **Restraint over flashy tricks** — WebGL backgrounds are visible on hero slides and subtle on regular slides
2. **Structure over decoration** — No heavy shadows, floating cards, or excessive padding boxes; structure is achieved through **large type + typographic contrast + grid whitespace**
3. **Content hierarchy defined by font size and type** — Largest serif = Main title, Medium serif = Subtitle, Large sans-serif = Lead, Small sans-serif = Body, Monospace = Metadata
4. **Images are first-class citizens** — Crop only bottom margins, preserving top, left, and right bounds; fix image grids with `height:Nvh`, never stretch with `aspect-ratio`
5. **Rhythm through hero slides** — Alternate between hero and non-hero slides to prevent visual fatigue
6. **Consistent terminology** — Use "Skills" consistently without confusing mixed translations

### Style B · Swiss International Style

> Violate any of these, and the presentation instantly drops from Swiss precision to generic slides.

1. **Single anchor accent** — A single deck uses exactly one accent color; never collage multiple high-saturation highlights
2. **Extreme type contrast** — Heading-to-body size ratio ≥ 8:1; KPIs must be "Data Heroes" (18-22% screen width)
3. **Strictly sans-serif** — Inter / Helvetica / Noto Sans SC; any serif font is an error
4. **Sharp rectangles and solid colors** — No gradients, shadows, or rounded corners (except hairline rules)
5. **Grid primacy** — All elements align to a 12-column grid; left-aligned with generous whitespace for asymmetric tension
6. **Hairlines as scalpels** — 1px ultra-fine dividing lines are sufficient; do not thicken or add drop shadows
7. **Dot matrices only on hero slides** — Body slides maintain clean solid backgrounds

## References & Inspiration

The two styles in this skill draw inspiration from:

**Style A · Editorial Magazine**:
- Guizang's talk "One-Person Company: Organizations Folded by AI" (April 22, 2026, 27 slides)
- *Monocle* magazine editorial typography and layouts
- Garry Tan's demo in "Thin Harness, Fat Skills"

**Style B · Swiss International Style**:
- Massimo Vignelli's NYC Subway and Unimark design systems
- *Helvetica Forever* typographic design language
- Josef Müller-Brockmann's classic grid systems
- Contemporary design: Acne Studios, Off-White, IKEA, Beck Design

Use these as aesthetic anchors.
