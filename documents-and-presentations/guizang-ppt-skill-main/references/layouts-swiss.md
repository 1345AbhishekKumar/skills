# Layouts · Style B Swiss International Typographic Style

22 registered original layouts · Strict modular grid · Each layout details purpose, skeleton, key classes, and dedicated animation recipes.

> ⚠️ These layouts are **not interchangeable** with Style A (Digital Magazine / E-Ink). Class names may share names but have different semantics (e.g., `h-hero` in Style A is serif, while in Style B it is ultra-light sans-serif 200). A single deck must stick to one style system.

---

## Swiss Locked Mode (Must Read First)

The golden source for this theme is `assets/template-swiss.html` in the repository (derived from the author's original reference PPT; the raw files are not distributed with the repo, and S01-S22 registered in `swiss-layout-lock.md` serve as its layout snapshot).

When generating body slides, do not treat Swiss style as a "freely customizable mix-and-match kit". By default, only use `S01-S22` registered in `references/swiss-layout-lock.md`. Every slide `<section>` must specify `data-layout="Sxx"`.

**Key Constraints**:

- Top headers default to left-aligned on the top-left content axis; do not place headings in the center of the slide.
- Do not invent body structures outside the original 22 pages on the fly. P23/P24 at the end of this document are historical experimental sections and are disabled by default.
- When a single large hero image is needed, use `S22 Image Hero`; when multiple images are needed, adapt the original matrix/brief skeletons of `S15/S16` into image grids.
- For location, route, residential address, or urban relationship slides, use `S08 + Swiss Map Component`; this is an extension of S08's right-hand slot, not a new body layout. Read `swiss-map-component.md` first.
- SVGs draw geometry only; do not place visible text inside SVGs. Place all labels in HTML.
- Run `node scripts/validate-swiss-deck.mjs index.html` after generation is complete.

---

## Design Language Baseline

**Color Palette** (`--accent` is defined by the theme, see `themes-swiss.md`)
- `--paper` Paper white background #ffffff (primary background)
- `--ink` Black ink typography #0a0a0a (primary text / inverted ink blocks)
- `--accent` Monochromatic accent anchor (IKB Blue default / Yellow / Green / Orange across four palettes)
- `--text-primary / secondary / helper` Three-tier text grayscale
- `--border-subtle` 1px hairline border #e0e0e0

**Typography**
- Fonts: `var(--sans)` Inter / Helvetica Neue + `var(--mono)` JetBrains Mono
- Font Weights: **200 (ExtraLight) display headlines** / **300 (Light) body text** / **600 (SemiBold) t-cat mini-labels**
- Large headlines follow actual slide usage in the original PPT: main headline `font-weight:200`, emphasized terms/numbers `font-weight:300`; do not make Swiss headlines heavy bold just because legacy CSS helpers contained 800/900
- Display font tight tracking: `letter-spacing:-.04em` / `line-height:.9`
- Monospace numerals: `font-feature-settings:"tnum","ss01"`

**Display Headline Size Tiering**
Square characters visually carry more density than Latin typography and cannot directly reuse standard `6.8vw-7vw` values without consideration. Scale headline sizes based on headline length:

| Headline Profile | Recommended Font Size |
|---|---|
| 1 line, short (≤ 8 words / chars) | `min(6.4vw,11.2vh)` |
| 2 lines, short (≤ 8 words / chars per line) | `min(5.8vw,10.2vh)` |
| 2 lines, moderate (9-12 words / chars per line) | `min(5.2vw,9.2vh)` |
| 3 lines or longer | Rewrite to shorten; if unmodifiable, use `min(4.6vw,8.2vh)` |

Rule: Prioritize shortening headlines before reducing font size; never let headlines crowd out lower graphics/text zones. English and numerical heroes can be larger, but methodology slides must remain restrained.

**Minimum Presentation Font Size & Weight Scale**
Swiss presentation style is not a dense web documentation page; during projection, 10-12px fine-print must never appear. Default minimum thresholds:

| Text Category | Minimum Font Size |
|---|---|
| Body paragraphs / primary explanations | `18px` |
| Card descriptions / lists / timeline details / captions / callouts | `16px` |
| Meta / kicker / mono labels / chart legends | `14px` |

When content is dense, first condense copy, split slides, or choose a higher-capacity Sxx layout; never resolve clutter by shrinking fine print below these thresholds. Captions, timeline annotations, KPI footnotes, and bottom notes must strictly observe this floor.

**Font Size & Weight Scale (Core Swiss Rule)** — "Larger is lighter, smaller is bolder" is an architectural rule, not subjective taste:

| Font Size Range | Recommended Weight | Typical Usage |
|---|---|---|
| ≥ 8vw | 200 (ExtraLight) | Cover display typography, mega KPI numerals, h-statement |
| 4-7.9vw | 200-300 | Section headers (h-xl / h-xl-zh), large numerals |
| 1.8-3.9vw | 300-400 | Medium titles, takeaway titles (≈1.8vw), medium numerals |
| 1-1.7vw / 16-20px | 400-500 | Body paragraphs, card descriptions, explanatory copy |
| 13-15px (small text) | 500-600 | Meta, kickers, corner tags, chart labels, caption accents |

**Hard Rules:**
- On any given slide, smaller elements must have a font weight ≥ larger elements (never use weight 300 for 16px body copy while using weight 500 for a 1.8vw title).
- Small text around 16px must reject weight 300 (too thin to read on screen); use a minimum of 400, recommended 500.
- Inside Cover / IKB inverted large headlines, emphasized words must use `italic + weight 300`, not the accent color (blue on blue is unreadable).

**Grid System** (Adapted from IBM Carbon 2x Grid)
- 16-column grid: `grid-template-columns:repeat(16,1fr)` + `gap:16px`
- Spacing tokens: `--sp-3` 8 / `--sp-4` 12 / `--sp-5` 16 / `--sp-6` 24 / `--sp-7` 32 / `--sp-8` 40 / `--sp-9` 48 / `--sp-10` 64 / `--sp-11` 80 / `--sp-12` 96 / `--sp-13` 160

**Canvas**
- `.canvas-card`: `100vw × 100vh`, square sharp corners without border-radius, padding `5.6vh 5vw 4.4vh`
- `body{background:var(--paper)}` — Does not use WebGL background
- Must retain the bottom-right `B Static` shortcut key. Low-power mode uses `body.low-power`, stopping WebGL/ASCII canvas RAF and Motion entry animations, persisted across refreshes via `localStorage`.

---

### P0 Alignment Rules (Check these 4 rules before generating any slide; violation = entire slide invalidated)

**1. Never doubly stack horizontal padding** ⚠️ Most frequent error
`.canvas-card` already includes `padding:5.6vh 5vw 4.4vh`.
`chrome-min` (header), main body content, and bottom footnotes are all child elements of `canvas-card`, **sharing the same 5vw boundary alignment**.
If you add `padding:5vh 5vw 4vh` inside the main body container, horizontal padding becomes `5vw + 5vw = 10vw`, making the body indented further than `chrome-min`, breaking bilateral alignment.

```html
<!-- ❌ WRONG: Body indented by an extra 5vw -->
<div class="canvas-card">
  <div class="chrome-min">...</div>
  <div style="flex:1;padding:5vh 5vw 4vh;...">Main content</div>
</div>

<!-- ✅ CORRECT: Body padding is 0, using grid gap for vertical spacing -->
<div class="canvas-card">
  <div class="chrome-min">...</div>
  <div style="flex:1;padding:0;display:grid;grid-template-rows:auto 1fr auto;gap:3vh">Main content</div>
</div>
```

Exception: `.slide.split .canvas-card{padding:0}` is overridden in CSS; in split mode, the two `.half` columns manage their own padding (typically `5.6vh 3.6vw 4.4vh`), which does not violate this rule.

**2. Kicker must be placed ABOVE the display title, never squeezed side-by-side**
Small labels (`.t-meta` / `.t-cat`) and display titles have a subordinate structural relationship and must be stacked **vertically**.

```html
<!-- ❌ WRONG: auto 1fr forces kicker and headline side by side -->
<div data-anim="head" style="display:grid;grid-template-columns:auto 1fr;gap:3vw;align-items:end">
  <div class="t-meta">METHODOLOGY · 03</div>
  <h2 class="h-xl-zh">Why N+1 Matters</h2>
</div>

<!-- ✅ CORRECT: Stacking vertically with flex column -->
<div data-anim="head" style="display:flex;flex-direction:column;gap:1.4vh">
  <div class="t-meta">METHODOLOGY · 03</div>
  <h2 class="h-xl-zh">Why N+1 Matters</h2>
</div>
```

**3. Dual constraint height capping `min(Xvw, Yvh)` where Y ≥ X × 1.6**
For standard 16:9 displays, 1vw : 1vh ≈ 1.78. If Y is constrained too tightly (e.g. `min(7vw, 10vh)`), large typography will be artificially clipped by the 10vh height limit rather than driven by the 7vw width scaling, making it look shrunken.
Empirical values:

| Usage | Recommended Value |
|---|---|
| h-hero mega statement | `min(11.6vw, 19vh)` |
| h-xl section title | `min(7vw, 12vh)` ~ `min(7.4vw, 13vh)` |
| Large numerical KPI | `min(8.4vw, 14vh)` |
| Medium number / sequence index | `min(4.6vw, 8.5vh)` ~ `min(5.6vw, 10vh)` |

**4. Use grid `gap` between canvas-card children, do not stack arbitrary margin/padding**
`.canvas-card` defaults to `display:flex;flex-direction:column`, and `chrome-min` includes `margin-bottom:48px` (`--sp-9`).
When laying out rows downward in the main area (head / content / footnote), **first choice** is `display:grid;grid-template-rows:...;gap:Nvh`, **second choice** is `flex column + gap`, and **strictly forbidden** is adding manual `margin-top` / `padding-top` inside individual child blocks (which clashes or tears against `chrome-min`'s margin-bottom).

**5. Bottom pagination safe zone: Main content must not collide with nav controls**
The bottom pagination dots are fixed at `bottom:2vh`, visually occupying space below `93vh`. The lowest elements of main content, image captions, chart notes, and timeline labels must stop cleanly above the safe area.

- The template provides `--nav-safe-bottom:8vh`, accessible via `.nav-safe-bottom` / `.nav-safe-bottom-tight`
- When P23 uses `.swiss-img-split.align-image-bottom`, the template automatically applies the safe zone to prevent image captions from colliding with navigation components

- Generated images must contain only the core visual subject; never draw headers, footers, titles, slide numbers, corner tags, borders, or signatures directly into the image bitmap

**Layout Diversity Hard Rules**
The Swiss theme features 22 registered layouts. Deck generation must actively showcase this diverse layout system rather than rendering every slide as generic `head + grid-reveal + card`:

- A 7-8 slide deck must utilize at least **6 distinct S-numbered layouts**
- Never use the same body structure across 3 consecutive slides (e.g., 3 consecutive S19 / plain card slides)
- If tasked with "testing the template" or "demoing effects", the deck must include: Cover, Closing, at least 1 comparison/timeline (S08/S11/S02), at least 1 structural diagram (S14/S17/S15), and at least 1 image layout (S22 or S15/S16 image grid)
- An image slide is not a newly invented page structure. Use S22 for single images, and adapt the original matrix/brief skeletons of S15/S16 for multi-image slots
- Before writing code for each slide, map out: `Slide No. → data-layout → Justification → Image Slots`; run the validator after generation

**Animation Principles (One semantic recipe per slide)**
- Never apply a monotonous fade-up everywhere; animations must be **semantically coupled to the graphics**: numeric scale pop-in, bar scaleY vertical rise, SVG ring stroke-dashoffset tracing, timeline node sequential illumination
- Easing tokens: `EASE_PROD` `cubic-bezier(.2,0,.38,.9)` for productive transitions (120-240ms), `EASE_ENTRY` `cubic-bezier(0,0,.3,1)` for expressive transitions (400-700ms)
- `playSlide` entry reveals all `[data-anim]` containers to `opacity:1`, with motion recipes overriding with `{opacity:[0,1]}`

---

## Visual + Code Dual-Dimension Review (Mandatory Post-Generation Step)

Never inspect HTML/CSS alone. High-fidelity Swiss style compliance requires assessment across both **browser visual rendering** and **code structure**:

1. Open both pages simultaneously: current `template-swiss.html` (golden source reference) and the modified deck; when feasible, compare against a previously accepted reference deck.
2. Allow entrance animations to stabilize (approx. 1-2s) before capturing screenshots. Do not mistake an animation in-flight state for "missing content" or "empty layout".
3. Check visual rendering first: headline weight, header clearance, image positioning, bottom safe zone clearance, and ensure captions are not obscured by navigation dots.
4. Cross-reference against similar layouts in the reference PPT rather than relying solely on raw CSS helpers; treat actual rendered layout and visual hierarchy as the source of truth.
5. Review the code to confirm the slide has not misused components belonging to other layouts (such as forcing P24 3-image evidence walls into P23, or using P7 charts for conceptual lists lacking real numbers).
6. If visuals drift, identify whether the root cause is **wrong layout selection**, **missing mandatory components**, **abuse of optional components**, or **spacing/safe-zone bugs**—never patch issues by arbitrarily hacking `margin`.
7. When extending templates, isolate new features in dedicated classes; never modify global foundational base classes to solve single-slide quirks.

### Original PPT Visual Anchors (Priority checkpoints during review)

| Visual Anchor | Original PPT Practice | Generation Rule |
|---|---|---|
| Display headline weight | Heavy reliance on `font-weight:200/300`; even if raw CSS helpers list 700/800/900, do not treat that as visual truth | Keep display headlines lightweight; the larger the size, the lighter the weight |
| Negative space | Content often occupies only the top half or center, reserving bottom space for nav and concise footnotes | Do not push content downward just to "fill the slide" |
| Dividing rules | 1px hairline rules appear strictly at chapter boundaries, evidence walls, and card hierarchies | Do not add dividing lines to every content block |
| Title & Content spacing | Generous airiness between title area and body text / diagrams | Use grid `gap` on complex slides; do not let content touch headlines |
| Timeline placement | Axis sits in the lower-middle, but labels never touch bottom nav | Horizontal timelines must verify both upper/lower labels and nav safe margins |
| Image slides | Images are evidence blocks, either serving as S22 hero visuals or placed in S15/S16 modular grids | Do not use unregistered custom image layouts |

### Components: Mandatory / Optional / Omissible

| Component | Rule |
|---|---|
| `.canvas-card` / `.chrome-min` | Mandatory on standard slides; split slides have independent chrome-min on left and right halves |
| `t-meta` / `t-cat` kicker | Mandatory in header zone, but omissible inside body cards; must sit above display headline |
| Display headline | Mandatory on chapter/argument slides; modular card slides may use smaller titles, but cannot lack slide-level anchors |
| `lead` explanatory text | Optional; omissible if headline is self-explanatory, but never place long narrative blocks directly touching titles |
| Image caption | Mandatory for S15/S16 multi-image grids; optional for S22 hero images where image is primary and metrics sit below |
| Hairline border / border-bottom | Optional; strictly for structural hierarchy, never for arbitrary decoration |
| KPI / Numerals | Use only when genuine quantitative data exists; do not fabricate numbers for conceptual explanations |
| `footnote` / bottom note | Optional; when present, must strictly avoid bottom navigation safe zones |
| `S08 + Swiss Map Component` | Dedicated to location/route/residence relationships; right map must contain points, connection lines, cards, and `+` / `-` / `DRAG` controls, see `swiss-map-component.md` |

### General-Purpose vs Specialized Layouts

| Classification | Layouts | Scope of Application |
|---|---|---|
| General Purpose | S01, S03, S08, S09, S10, S11, S19 | Suitable for most narrative decks provided content matches structure |
| Conditionally General | S04, S05, S13, S16 | Dependent on exact item counts: precisely 3, 4, or 6 items |
| Data-Specific | S02, S06, S07, S18, S20, S21, S22 | Requires real dates, metrics, percentages, or case study figures |
| Structural-Specific | S14, S15, S17 | Requires closed loops, matrix grids, or ecosystem hierarchies; unsuitable for ordinary text paragraphs |

---

## 22 Registered Layouts

### P1 · Cover · Opening Slide

**Purpose**: Deck opening / Theme manifesto.
**Applicable Content**: Cover / Chapter title slide / Theme statement. **Pure typographic structure** (main title + subtitle + metadata), does not hold raw data.

**Default Recommendation: Full-bleed IKB + ASCII Dynamic Field** ⭐
- `<section class="slide accent">` Full-bleed IKB Blue, **not** light white background
- First element inside `.canvas-card` is `<canvas class="ascii-bg" aria-hidden="true"></canvas>`; bottom IIFE script automatically animates a 2D sin/cos mathematical noise field
- Inverted display headline in weight 200; micro-emphasis uses italics (`font-style:italic;font-weight:300`), not IKB blue (blue text on blue background is invisible)
- **Do not** add an oversized number "01" — `chrome-min` already indicates `01 / NN`
- Pairs with P9 Closing half-bleed IKB to create an opening full-bleed IKB ↔ closing half-bleed IKB color loop

**Key Classes**: `.slide.accent` `.ascii-bg` + `min(11.6vw,19vh)` dual-constraint display typography
**Animation Recipe**: `hero` — Continuous ASCII field respiration, sequential fade-up entrance for text

**Sample Code (Default IKB Variant)**:
```html
<section class="slide accent" data-animate="hero">
  <div class="canvas-card">
    <canvas class="ascii-bg" aria-hidden="true"></canvas>
    <div class="chrome-min">
      <div class="l">[Required] Deck Title · Issue / Field Note Number</div>
      <div class="r">SS · 26.05.10 · 01 / NN</div>
    </div>
    <div style="flex:1;padding:0;display:grid;grid-template-rows:auto 1fr auto;gap:2.6vh">
      <div data-anim="kicker" class="t-meta" style="color:rgba(255,255,255,.78);letter-spacing:.22em">[Required] Section Name En</div>
      <h1 data-anim="title" style="align-self:center;font-family:var(--sans),var(--sans-zh);font-weight:200;font-size:min(11.6vw,19vh);line-height:.94;letter-spacing:-.025em;color:#fff">[Required] Primary Headline<br/>(Optional <span style="font-style:italic;font-weight:300">italic</span> emphasis)</h1>
      <div data-anim="bottom" style="display:grid;grid-template-rows:auto auto;gap:1.6vh;border-top:1px solid rgba(255,255,255,.22);padding-top:2vh">
        <div data-anim="lead" class="lead" style="max-width:52ch;color:rgba(255,255,255,.86);font-weight:300">[Required] 1-2 line subtitle or opening hook setting the tone.</div>
        <div style="display:flex;justify-content:space-between;align-items:end">
          <div class="t-meta" style="color:rgba(255,255,255,.6)">[Optional] Author · Date · Origin</div>
          <div class="t-meta" style="color:rgba(255,255,255,.6)">→ swipe / arrow keys</div>
        </div>
      </div>
    </div>
  </div>
</section>
```

**Classic Variant (Left Ink + Right Paper Split)** — Use only when full-bleed IKB conflicts with content tone:
```html
<section class="slide" data-animate="cover-reveal">
  <div class="canvas-card cover-split">
    <div class="cover-ink">
      <span class="t-cat">Volume 18 · 2026</span>
      <h1 class="h-hero">Thin Harness,<br>Fat Skills.</h1>
      <span class="t-meta">— Kevin · 2026-05</span>
    </div>
    <div class="cover-paper">
      <p class="lead">Thin harness layer, rich and capable skills.</p>
      <ul class="meta-list">
        <li>22 PAGES</li><li>SWISS · IKB</li><li>MP-75</li>
      </ul>
    </div>
  </div>
</section>
```

---

### P2 · Vertical Timeline · Vertical Milestone Timeline

**Purpose**: Evolutionary comparison, chronological shift, version milestones (2-5 time nodes).
**Applicable Content**: **Chronological evolution with quantitative metrics**. Each node must feature "Year + Quantitative Metric (e.g. 1× / 4× multiplier / unit number) + Description". If nodes lack metrics, use P11 Horizontal Timeline instead.
**Skeleton**: Left axis column with 12px dot + 1px dashed rule / Right node details (Year + Large metric + Label + Description).
**Key Classes**: `.timeline-v` `.tl-node` `.tl-axis` (12px fixed width, absolute positioned dot prevents misalignment) `.kpi-row-4`
**Animation Recipe**: `timeline-vertical` — Sequential top-to-bottom node illumination (dot pops & expands → text slides in horizontally)
**Grid Rule**: Axis column = 12px fixed; dot uses `position:absolute;left:50%;transform:translateX(-50%)` to align with dashed axis
**Sample Code**:
```html
<section class="slide" data-animate="timeline-vertical">
  <div class="canvas-card">
    <header class="chrome-min">...</header>
    <div class="timeline-v">
      <div class="tl-node">
        <div class="tl-axis"><span class="dot"></span></div>
        <div class="tl-body">
          <span class="yr">2023</span>
          <span class="multi">1<small>×</small></span>
          <p class="desc">Prompt Engineering Era</p>
        </div>
      </div>
      <!-- Repeat N tl-node elements, axis line continuous -->
    </div>
  </div>
</section>
```

---

### P3 · Statement · Minimalist Statement

**Purpose**: Core thesis, chapter kickoff, slogan. One single takeaway sentence + minimal graphic accent.
**Applicable Content**: **Pure qualitative assertion / Slogan / Chapter transition**. Condense one thought to 8-12 words, **no lists or raw data**. If data backing is needed, use P18 Why Now; for covers, use P1.
**Skeleton**: Left 1/3 negative space + center giant statement (8-10vw, weight 200) + bottom-right footnote + bottom hairline.
**Key Classes**: `.h-statement` (9.6vw, letter-spacing:-.05em) `.stmt-anchor`
**Animation Recipe**: `statement-rise` — Word-by-word staggered rise (180ms stagger) + footnote fade-in
**Sample Code**:
```html
<section class="slide" data-animate="statement-rise">
  <div class="canvas-card">
    <header class="chrome-min">...</header>
    <h1 class="h-statement">
      <span>Build it</span> <span>once.</span><br>
      <span>It runs</span> <span>forever.</span>
    </h1>
    <span class="stmt-anchor">— Statement 03</span>
  </div>
</section>
```

---

### P4 · Six Cells · 6-Cell Modular Definition

**Purpose**: 6 parallel concepts or feature definitions.
**Applicable Content**: **6 equivalent concepts / feature items** (item count must = 6; use P5 for fewer, P15/P16 for more). Each cell holds only "Lucide icon + Number + Short title + One-line description", **no expanded paragraphs or charts**.
**Skeleton**: 2×3 grid / Lucide icon + number + title + one-line description per cell / hairline dividers between cells.
**Key Classes**: `.cell-6` `.cell-icon-row` `.cell-num`
**Animation Recipe**: `six-cells` — 6 cells illuminate in Z-pattern (L→R, T→B, 90ms stagger)
**Note**: **Do not draw custom inline SVG icons**; use `<i data-lucide="bookmark"></i>` with Lucide.
**Sample Code**:
```html
<div class="cell-6">
  <div class="cell">
    <i data-lucide="square-stack"></i>
    <span class="cell-num">01</span>
    <h4>Skill File</h4>
    <p>Pure markdown, editable by human and agent</p>
  </div>
  <!-- 5 more -->
</div>
```

---

### P5 · Three Sub-cards · 3 Horizontal Sub-cards

**Purpose**: 3-step processes, 3 category comparisons (light differentiation).
**Applicable Content**: **3 equivalent concepts / steps** (item count must = 3). Homogeneous structure, **no dramatic metric divergence** (if metrics diverge substantially, use P6 KPI Tower). Holds slightly more text than P4 (Index + Title + 1-2 line description).
**Skeleton**: Left display headline + description + top hairline / Right 3 horizontally stacked sub-cards.
**Key Classes**: `.sub-card-stack` `.sub-card` (`.card-fill` light grey background, sharp corners)
**Animation Recipe**: `sub-stack` — Display headline entrance → 3 cards slide in sequentially from right (140ms stagger)
**Sample Code**:
```html
<div class="grid-2-9">
  <div class="lead-col">
    <span class="t-cat">Three Forces</span>
    <h2 class="h-xl">Distilled into Three Facts</h2>
  </div>
  <div class="sub-card-stack">
    <article class="card-fill sub-card">
      <span class="big-num">01</span>
      <h4>Skill File</h4>
      <p>...</p>
    </article>
    <!-- 2 more -->
  </div>
</div>
```

---

### P6 · KPI Tower · Stepped Column KPI Bars

**Purpose**: 4 comparative metrics using visual bar heights to express hierarchical differentiation.
**Applicable Content**: **4 comparative quantitative metrics** (must have real numbers; bar height is driven by data). Typical usage: Cost, capacity, throughput, efficiency metrics. **Forbidden** for conceptual lists lacking metrics (use P4/P5).
**Skeleton**: 4 equal columns; each column has a bottom IKB blue vertical bar of distinct height (data-driven) + top icon + center mega numeral + bottom label.
**Key Classes**: `.kpi-tower-row` `.bar-tower` (min-height:6vh, max:36vh) `.tower-cap`
**Animation Recipe**: `tower-grow` — Labels appear → numerals scale-pop in → towers scaleY up from 0 (transform-origin:bottom)
**Sample Code**:
```html
<div class="kpi-tower-row">
  <div class="tower-col">
    <i data-lucide="layers"></i>
    <span class="num-mega">90K</span>
    <span class="lbl">Skills</span>
    <div class="bar-tower" style="--h:36vh"></div>
  </div>
  <!-- 3 more with varying heights -->
</div>
```

---

### P7 · H-Bar Chart · Horizontal Bar Ranking Chart

**Purpose**: Multi-item ranking comparisons / percentage distribution (5-10 items).
**Applicable Content**: **5-10 comparative quantitative metrics** (must have genuine percentages / benchmark scores / metrics; bar width is data-driven). Typical usage: Benchmark rankings, market shares, survey distributions. ⚠️ **Strictly forbidden for conceptual lists without numbers** (use P4/P5/P15) — fabricated numbers damage credibility.
**Skeleton**: Top display headline / center negative space / lower half horizontal bar list (each row: text label + 1px blue bar scale 0→target width + trailing number).
**Key Classes**: `.h-bar-chart` `.bar-row` `.bar-fill` (scaleX animation)
**Animation Recipe**: `hbar-grow` — Display headline entrance → row widths expand sequentially 0→target (transform-origin:left) + numeral count-up
**Sample Code**:
```html
<div class="h-bar-chart">
  <div class="bar-row">
    <span class="bar-lbl">Anthropic Advisor</span>
    <span class="bar-fill" style="--w:84%"></span>
    <span class="bar-num">84</span>
  </div>
  <!-- N more -->
</div>
```

---

### P8 · Duo Compare · Dual-Track Comparison

**Purpose**: Before/After, A vs B, Old vs New comparison.
**Applicable Content**: **Binary contrast** (must have exactly 2 items). Bilateral structure is homogeneous (t-cat tag + display headline + paragraph / bullet description). Typical usage: Old vs new workflows, manual vs AI, user perspective vs developer perspective.
**Skeleton**: Left and right split screens separated by a 1px vertical hairline rule / Independent t-cat + display headline + description on each side.
**Key Classes**: `.duo-compare` `.duo-half` `.vrule` (scaleY opening)
**Animation Recipe**: `duo-mirror` — Central vertical rule expands scaleY 0→1 → left and right headings and copy mirror entrance
**Sample Code**:
```html
<div class="duo-compare">
  <div class="duo-half">
    <span class="t-cat">Before</span>
    <h2>Delegate to Model</h2>
  </div>
  <span class="vrule"></span>
  <div class="duo-half">
    <span class="t-cat">After</span>
    <h2>Delegate to Code</h2>
  </div>
</div>
```

---

### P9 · Closing Manifesto · Closing Manifesto & Takeaways

**Purpose**: Entire deck closing slide.
**Applicable Content**: **Deck conclusion** (appears exactly once per deck). Fixed structure: Left manifesto statement + Right 3 key takeaways (Number + Title + One-line description). **Cannot be used mid-deck** (would conflict with P1 cover).

**Default Recommendation: Left IKB + ASCII / Right Paper White Takeaways** ⭐
- Uses `<section class="slide split">` + Left `.half.b-accent` + ASCII canvas + Right white background takeaways
- Forms an opening full-bleed IKB ↔ closing half-bleed IKB color loop with P1 Cover
- Right takeaway item 03 uses `var(--accent)` highlight, stitching the IKB blue across both halves
- Display headline inverted white weight 200, italic emphasis (background is already blue; do not reuse `var(--accent)`)

**Key Classes**: `.slide.split` `.half.b-accent` `.ascii-bg` (auto-initialized via IIFE)
**Animation Recipe**: `split-statement` — Left IKB headline characters rise sequentially → Right takeaways follow in cascade

**Sample Code (Default IKB Variant)**:
```html
<section class="slide split" data-animate="split-statement">
  <div class="canvas-card">
    <div class="split-half">
      <!-- Left Half · IKB + ASCII Breathing Field -->
      <div class="half b-accent" style="padding:5.6vh 3.6vw 4.4vh;justify-content:space-between;position:relative;overflow:hidden">
        <canvas class="ascii-bg" aria-hidden="true"></canvas>
        <div class="chrome-min" style="margin-bottom:0;position:relative;z-index:1">
          <div class="l">NN / NN</div>
          <div class="r">CLOSING</div>
        </div>
        <div data-anim="manifesto" style="display:flex;flex-direction:column;gap:2vh;position:relative;z-index:1">
          <div class="t-meta" style="color:rgba(255,255,255,.78);letter-spacing:.22em;margin-bottom:1.6vh">MANIFESTO</div>
          <h2 style="font-family:var(--sans),var(--sans-zh);font-size:min(8vw,14vh);line-height:.94;letter-spacing:-.025em;font-weight:200;color:#fff">[Required] Build a model.<br/>Run <span style="font-style:italic;font-weight:300">forever</span>.</h2>
          <div style="font-family:var(--sans),var(--sans-zh);font-size:max(13px,1vw);line-height:1.6;color:rgba(255,255,255,.82);font-weight:300;max-width:36ch;margin-top:1.4vh">[Required] Grounding takeaway footnote.</div>
        </div>
        <div data-anim="signature" style="display:flex;justify-content:space-between;align-items:end;border-top:1px solid rgba(255,255,255,.22);padding-top:2vh;position:relative;z-index:1">
          <div class="t-meta" style="color:rgba(255,255,255,.62)">[Optional] Author · Title</div>
          <div class="t-meta" style="color:rgba(255,255,255,.62)">YY.MM.DD</div>
        </div>
      </div>
      <!-- Right Half · White Takeaways, Item 03 highlighted in IKB Blue -->
      <div class="half" style="padding:5.6vh 3.6vw 4.4vh;justify-content:space-between">
        <div class="chrome-min"><div class="l">TAKEAWAYS</div><div class="r">03 RULES</div></div>
        <div data-anim="rules">...</div>
        <div class="t-meta" style="color:var(--text-helper);text-align:right">→ END OF FIELD NOTE</div>
      </div>
    </div>
  </div>
</section>
```

**Classic Variant (`.closing-split` Ink Dual-Split)** — Use when cover did not use full-bleed IKB:
```html
<div class="closing-split">
  <div class="cl-ink">
    <p class="line-mega">Build it<br>once.</p>
    <p class="line-mega">It runs<br>forever.</p>
  </div>
  <div class="cl-paper">
    <ul class="takeaway-list">
      <li><span class="num">01</span><h4>Skill</h4><p>...</p></li>
      <!-- 2 more -->
    </ul>
  </div>
</div>
```

---

### P10 · Dot Matrix Statement · Dot Matrix Accent Statement

**Purpose**: Second statement slide / Chapter break / Visual breathing room.
**Applicable Content**: **Slogan / Metaphor / Chapter transition** (similar to P3, but adorned with geometric dot matrix patterns). Used within a deck to **avoid placing two consecutive P3 slides**; typically serves as a visual palette cleanser before complex definitions.
**Skeleton**: Center 7vw giant 3-line statement / Top-right 36vw dot matrix + Bottom-left outlined circle matrix.
**Key Classes**: `.dot-mat` (SVG mask solid dots) `.ring-mat` (outlined rings) `.cross-mat` (cross grid)
**Animation Recipe**: `matrix-statement` — Text enters line by line → dot matrix mask-position slides left to right
**Sample Code**:
```html
<div class="canvas-card">
  <span class="ring-mat" style="left:5vw;bottom:5vh;width:18vw;height:18vw"></span>
  <h1 class="h-statement">Build a thin harness.<br>Write fat skills.<br>Codify everything.</h1>
  <span class="dot-mat" style="right:0;top:0;width:36vw;height:36vw"></span>
</div>
```

---

### P11 · Horizontal Timeline · Horizontal Step Timeline

**Purpose**: Multi-step workflows (4-7 steps), chronological progression.
**Applicable Content**: **4-7 step linear workflows** (each step has only a name/label, without expansive descriptions or metrics). If steps require deep descriptions, use P5; if quantitative metrics exist, use P2. **Forbidden** for cyclic workflows (use P14).
**Skeleton**: Top display headline / Center 1px hairline horizontal axis + N uniformly spaced nodes (8×8 square markers + top mono index + bottom step name).
**Key Classes**: `.timeline-h` `.tl-h-node` `.tl-h-axis`
**Animation Recipe**: `timeline-walk` — Nodes illuminate left to right along the axis (220ms per node)
**Alignment Note**: Horizontal timeline labels rely on `translateX(-50%)` for horizontal centering. In animations involving vertical displacement, always write full `transform: translate(-50%, y)` keyframes rather than `y` alone, otherwise labels will detach from dots when animation ends.
**Sample Code**:
```html
<div class="timeline-h">
  <span class="tl-h-axis"></span>
  <div class="tl-h-node">
    <span class="num">01</span>
    <span class="dot"></span>
    <span class="lbl">Investigate</span>
  </div>
  <!-- 4-6 more -->
</div>
```

---

### P12 · Manifesto + Ink Banner · Manifesto & Full-Width Ink Strip

**Purpose**: Intermediate conclusion, chapter bottom closure, slogan + strong visual anchor.
**Applicable Content**: **Chapter conclusion / Milestone manifesto** (used mid-deck rather than at deck conclusion, which is reserved for P9). Carries a 3-part structure: assertion + brief explanation + full-width ink band, no raw data.
**Skeleton**: Upper half holds left t-cat + 4-line display headline + right concise paragraph / Lower half holds full-width ink banner (zero margins) + inverted text + Lucide icon matrix.
**Key Classes**: `.manifesto-top` `.ink-banner-full` (`margin:0 -5vw -4.4vh` cancels parent padding)
**Animation Recipe**: `manifesto` — Display text rises in 3 staggered blocks → bottom ink band expands horizontally scaleX 0→1 → inverted text fades in
**Note**: Small text in the upper right is **top-aligned to the right-hand headline baseline** (`align-items:flex-start;padding-top:1.2vw`).

---

### P13 · Three Forces Cards · Three-Column Broadsheet Cards

**Purpose**: 3 parallel deep conceptual cards (each = giant index + title + dual-column text).
**Applicable Content**: **3 deep conceptual pillars** (count = 3; accommodates richer text than P5). Each card holds rich copy (giant index numeral + headline + 2-column description). 01/02/03 are indexing anchors rather than raw metrics. Typical usage: Three counter-arguments, three driving forces, three primary pillars.
**Skeleton**: Top display headline / 3 equal columns (each: giant 8vw index + hairline + headline + dual-column body copy).
**Key Classes**: `.three-forces-grid` `.tf-col` `.tf-num`
**Animation Recipe**: `three-forces` — 3 columns slide up sequentially with staggered entry

---

### P14 · Loop Diagram · Closed-Loop Cycle Diagram

**Purpose**: Closed-loop processes, flywheels, self-reinforcing cycles (3-5 phases).
**Applicable Content**: **Cyclic architectures and workflows** (feedback loops, CI/CD loops, autonomous self-improvement loops). Must form a true closed cycle; linear sequences must use P11 instead.
**Skeleton**: Left display headline + takeaway / Right circular loop diagram (SVG circle with animated dashoffset + peripheral phase cards + directional arrows).
**Key Classes**: `.loop-diagram` `.loop-svg` `.loop-stage`
**Animation Recipe**: `loop-draw` — SVG circle traces around path → phase cards pop in around circumference

---

### P15 · Image Matrix + Hero Stat · Matrix Grid with Hero Metric

**Purpose**: 8-12 item catalog/matrix + summary aggregate metric.
**Applicable Content**: **8-12 homogeneous items / visual tiles + 1 summary KPI**. Typical usage: Ecosystem toolkits, template showcase matrices, feature catalogs with a bottom summary takeaway.
**Skeleton**: Upper 2×4 or 2×6 thumbnail/tile matrix / Lower full-width bar with giant summary metric + context description.
**Key Classes**: `.matrix-grid` `.matrix-tile` `.matrix-hero-stat`
**Animation Recipe**: `matrix-reveal` — Matrix tiles fade in sequentially → bottom hero metric counts up

---

### P16 · Multi-card Brief · Micro-Card Broadsheet

**Purpose**: 6 concise newsflashes, feature snippets, or research findings.
**Applicable Content**: **6 bite-sized bullet points / findings** (count = 6). Each item holds an index tag, bold summary phrase, and 1-line detail. Sits between P4 (concept definition) and P15 (large matrix).
**Skeleton**: 3×2 compact card layout with hairline borders.
**Key Classes**: `.brief-grid` `.brief-card`
**Animation Recipe**: `brief-stagger` — Cards cascade into view with short rapid delays

---

### P17 · System Diagram · Concentric System Architecture

**Purpose**: Hierarchical architecture, concentric layered systems, core-to-edge models.
**Applicable Content**: **Multi-layer nested system architecture** (Kernel / Middleware / Application or Core / Platform / Ecosystem). Requires true structural concentricity or hierarchical nesting.
**Skeleton**: Left explanatory text & legend / Right SVG concentric rings with radial callout connectors and labels.
**Key Classes**: `.system-diagram` `.concentric-rings`
**Animation Recipe**: `concentric-expand` — Rings scale outward from core → connector callouts trace outwards

---

### P18 · Why Now · 3 Arguments with Giant Baseline Numbers

**Purpose**: 3 logical arguments, each anchored by a bottom quantitative metric.
**Applicable Content**: **3 key arguments + 1 supporting quantitative metric per argument**. Each column = t-cat label + headline + paragraph + bottom mega numeral (percentage, year, or multiplier). Final column highlighted in IKB Blue represents the "linchpin argument".
**Skeleton**: Top display headline / Center 3 columns (each: t-cat + title + description) / Column bases hold 8.4vw mega numbers (01 / 02 / 03, last column highlighted in IKB blue).
**Key Classes**: `.why-now-grid` `.why-col` `.why-num-bottom` (8.4vw, weight 200)
**Animation Recipe**: `why-now` — 3 columns advance vertically → bottom numbers count up
**Note**: Mega numbers share uniform font size; highlight only the last column with color (IKB blue), **do not** use bold weight.

---

### P19 · Four Cards · 4-Column Equal Cards

**Purpose**: 4 parallel features/modules of equal weight.
**Applicable Content**: **4 equal-priority features / modules** (count = 4, completely homogeneous structure). Each item = t-meta index + display title + paragraph description. Purely qualitative, no quantitative charts. More balanced than P5 (3 steps), more text-focused than P6 (metric heights).
**Skeleton**: Top 80px IKB blue hairline accent + dual-line headline / 4 equal-width columns below (each: t-meta top "— 01 / SLASH" + display title + paragraph description).
**Key Classes**: `.four-cards` `.fc-col`
**Animation Recipe**: `four-cards` — Top blue rule expands width 0→100% → 4 columns push up from below (110ms stagger)
**Note**: **Do not** use 9px circular decorative dots (conflicts with sharp rectangular design language); use `.t-meta` text instead.

---

### P20 · Stacked KPI Ledger · Vertical KPI Financial Ledger

**Purpose**: 4-6 rows of critical metrics in a clean vertical ledger layout (each row = number + label + icon).
**Applicable Content**: **4-6 core data ledger entries** (each row must have genuine metric + label + icon). Vertical ledger format ideal for financial metrics, KPI dashboards, and critical performance indicators. Holds more data points than P6 KPI Tower with a lighter visual footprint (no bar height comparisons).
**Skeleton**: Each row divided by a hairline rule / Left mega numeral (height-constrained `min(13vw,16vh)` to prevent overflow) / Center label / Right Lucide icon.
**Key Classes**: `.stacked-ledger` `.ledger-row` (border-bottom:1px solid var(--border-subtle)) `.ledger-num`
**Animation Recipe**: `stacked-ledger` — Numbers rise per row → labels slide left → icons pop in (180ms stagger per row)
**Note**: **Font size must be height-capped** (`font-size:min(13vw, 16vh)`), otherwise the bottom rows will clip off screen on standard 16:9 displays.

---

### P21 · Tech Spec Sheet · Engineering Specification Sheet

**Purpose**: Product specifications, benchmark datasets, baseline performance matrices (multi-KPI + vertical bar visual accents).
**Applicable Content**: **Technical specifications / benchmarks / performance baselines** (must have authentic multi-dimensional data, 3 KPIs + 9 vertical bars = 12+ data points). Typical usage: Model benchmark scores, API latency distributions, load test matrices. Highest data density layout in the deck.
**Skeleton**: Left 4-line display headline / Center 3 KPIs (top hairline + number + unit) / Lower right 9 staggered vertical bars / Bottom mega numeral + yearly goal + 3 tags + bottom-right MP-XX + slide number.
**Key Classes**: `.tech-spec` `.spec-title-col` `.spec-kpi-grid` `.spec-bars` (`.bar-vert`, scaleY bounce, transform-origin:bottom)
**Animation Recipe**: `tech-spec` — Hero area fades in → headline enters → KPI top rules trace sequentially → bottom mega number pops → vertical bars scaleY up from baseline (50ms stagger)
**Note**: Lower right vertical bar matrix must be **bottom-aligned** and **must not exceed the right-hand margin**.

---

### P22 · Image Hero · Mixed Media Case Study Hero

**Purpose**: Case study presentation, product visual + grounded data, chapter visual cover.
**Applicable Content**: **Case studies / Product releases / Illustrated chapter covers** (must feature authentic image assets + 3 key metrics). Typical usage: Product screenshot + critical metrics, case study visual + ROI, user feedback screenshot + retention rate. **Forbidden when authentic images are unavailable** (generic grey placeholders ruin the aesthetic).
**Skeleton**: Upper half 60% full-width image + top-left white title card overlay (top:11vh for ample breathing room) / Lower half 40% long narrative description + 3-column KPIs ($ / 127× / 100%).
**Key Classes**: `.image-hero` `.hero-img-wrap` (60vh) `.hero-overlay-block` `.hero-stats`
**Animation Recipe**: `image-hero` — Image slowly zooms out (scale 1.05→1) → white title block opens scaleX 0→1 → 3 KPI top lines trace sequentially
**Note**:
- Prioritize local files `images/{slide-number}-{semantic-slug}.png` (generated via GPT-M 2.0 or user-provided assets); avoid defaulting to external Unsplash links
- Ensure lower content does not crowd the bottom edge of the image; use `.image-hero-body` to provide consistent upper breathing room in the bottom half
- The 3 KPI numerals must be height-constrained (`min(4.6vw, 7.6vh)`), with small text anchored to column bases using `margin-top:auto` to prevent overlapping bottom nav dots
- Maintain uniform column heights (do not set `align-items:start` on the grid; allow columns to stretch to equal height)

**Sample Code**:
```html
<section class="slide light" data-animate="image-hero">
  <div class="canvas-card" style="padding:0;display:flex;flex-direction:column;overflow:hidden">
    <div data-anim="img" style="position:relative;flex:0 0 60%;overflow:hidden;background:var(--grey-1)">
      <img src="images/22-product-scene.png" alt="[Required] Image description" loading="eager"
           style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 30%">
      <div class="chrome-min" style="position:absolute;top:0;left:0;right:0;color:rgba(255,255,255,.9);padding:5.6vh 5vw 0">
        <div class="l">Section · Case / Visual Evidence</div>
        <div class="r">22 / NN</div>
      </div>
      <div data-anim="title-block" style="position:absolute;left:5vw;top:11vh;background:var(--paper);padding:3.2vh 3.2vw;max-width:40vw">
        <div style="font-family:var(--sans),var(--sans-zh);font-weight:200;font-size:min(5.2vw,9vh);line-height:1;letter-spacing:-.035em;color:var(--text-primary)">
          [Required] Image<br>Evidence
        </div>
      </div>
    </div>
    <div data-anim="kpi" class="image-hero-body">
      <div style="max-width:48ch;font-family:var(--sans),var(--sans-zh);font-size:max(15px,1.3vw);line-height:1.55;font-weight:300;color:var(--text-primary);letter-spacing:-.005em">
        [Required] 1-2 lines explaining why this image is significant, without repeating the headline.
      </div>
      <div class="image-hero-stats" style="gap:4vw">
        <div style="display:flex;flex-direction:column;gap:.6vh"><div style="height:1px;background:var(--ink)"></div><div class="t-meta">Metric 01</div><div style="font-family:var(--sans);font-weight:200;font-size:min(4.6vw,7.6vh);line-height:.95;letter-spacing:-.04em">12×</div><div style="height:1px;background:var(--border-subtle);margin-top:auto"></div><p class="body-sm">[Required] Metric description</p></div>
        <div style="display:flex;flex-direction:column;gap:.6vh"><div style="height:1px;background:var(--ink)"></div><div class="t-meta">Metric 02</div><div style="font-family:var(--sans);font-weight:200;font-size:min(4.6vw,7.6vh);line-height:.95;letter-spacing:-.04em">3.4h</div><div style="height:1px;background:var(--border-subtle);margin-top:auto"></div><p class="body-sm">[Required] Metric description</p></div>
        <div style="display:flex;flex-direction:column;gap:.6vh"><div style="height:1px;background:var(--ink)"></div><div class="t-meta">Metric 03</div><div style="font-family:var(--sans);font-weight:200;font-size:min(4.6vw,7.6vh);line-height:.95;letter-spacing:-.04em;color:var(--accent)">100%</div><div style="height:1px;background:var(--border-subtle);margin-top:auto"></div><p class="body-sm">[Required] Metric description</p></div>
      </div>
    </div>
  </div>
</section>
```

---

## Historical Experimental Zone (Disabled by Default)

P23/P24 below were early experimental explorations for mixed media layouts. They do not belong to the original 22 pages and should not be used for production generation by default. Unless the user explicitly requests experimental image layouts, please use S22 or the image slots in S15/S16.

### P23 · Swiss Image Split · Split Text & Image (Experimental, Disabled by Default)

**Purpose**: Accompanying an argument with a documentary photo, infographic, UI screenshot, or system diagram.
**Applicable Content**: **One core thesis + One core image**. Suited for "Left display title + Right image evidence" or "Left image + Right description". If the image is the primary focus and requires KPIs, use P22; for multiple images, use P24.
**Skeleton**: Header stacked vertically in `.canvas-card` / Main body `.swiss-img-split` in two columns (5:7 or reverse 7:5) / `.swiss-img-caption` below image.
**Key Classes**: `.swiss-img-split` `.swiss-img-copy` `.frame-img.r-16x10.fit-contain|cover` `.swiss-img-caption`
**Animation Recipe**: `grid-reveal`
**Note**:
- Because the right image occupies significant width, keep headlines within 3 lines and limit body text to 2-3 concise paragraphs or 3 bullets

```html
<section class="slide light" data-animate="grid-reveal">
  <div class="canvas-card">
    <div class="chrome-min">
      <div class="l">Section · Visual Argument</div>
      <div class="r">23 / NN</div>
    </div>
    <div style="flex:1;padding:0;display:grid;grid-template-rows:auto 1fr;gap:5vh">
      <div data-anim="head" style="display:flex;flex-direction:column;gap:1.4vh">
        <div class="t-meta">Evidence · GPT-M 2.0</div>
        <h2 style="font-family:var(--sans),var(--sans-zh);font-weight:200;font-size:min(7vw,12vh);line-height:.96;letter-spacing:-.035em">[Required] Core thesis statement</h2>
      </div>
      <div class="swiss-img-split align-image-bottom" data-anim="up">
        <div class="swiss-img-copy">
          <div class="t-cat" style="color:var(--accent)">Why it matters</div>
          <p class="lead" style="font-weight:300;max-width:36ch">[Required] 2-3 lines explaining relationship between image and thesis.</p>
          <div class="body" style="font-weight:300;color:var(--text-secondary)">[Required] 2-3 short bullets or concise copy, maintaining left alignment and ample white space.</div>
        </div>
        <figure class="tile">
          <div class="frame-img r-16x10 fit-contain">
            <img src="images/23-visual-evidence.png" alt="[Required] Image description">
          </div>
          <figcaption class="swiss-img-caption"><strong>[Required] Image Title</strong><span>16:10 · fit-contain</span></figcaption>
        </figure>
      </div>
    </div>
  </div>
</section>
```

---

### P24 · Swiss Evidence Grid · Multi-Image Evidence Wall (Experimental, Disabled by Default)

**Purpose**: 3 parallel images, screenshots, or charts illustrating an evidence chain or multi-case comparison.
**Applicable Content**: **2-3 homogeneous images**. Suited for UI redesign screenshot trios, 3-phase flowchart graphics, 3 case study photos, or 3 mini data charts. Mixing mismatched image types breaks Swiss order.
**Skeleton**: Header stacked vertically / `.swiss-img-grid` 3 columns / Each tile shares the same `.h-22` or `.h-26` height.
**Key Classes**: `.swiss-img-grid` `.frame-img.h-22|h-26` `.fit-contain` `.swiss-img-caption`
**Animation Recipe**: `grid-reveal`
**Note**:
- Images in the same set must share identical aspect ratios, heights, and margin densities; do not mix 16:9, 4:3, and tall screenshots
- Ample buffer must separate the title area from the image area; `.swiss-img-grid` in the template includes default top spacing, only add `.tight` if the outer grid already provides generous gap
- UI/Infographics use `.fit-contain`; photos use `cover`
- If original user screenshots have chaotic aspect ratios, first apply CleanShot X-style programmatic framing per `screenshot-framing.md`; only regenerate via GPT-M 2.0 if screenshots are too narrow, tall, or require information redesign

```html
<section class="slide light" data-animate="grid-reveal">
  <div class="canvas-card">
    <div class="chrome-min">
      <div class="l">Section · Evidence Grid</div>
      <div class="r">24 / NN</div>
    </div>
    <div style="flex:1;padding:0;display:grid;grid-template-rows:auto 1fr;gap:6vh">
      <div data-anim="head" style="display:flex;flex-direction:column;gap:1.4vh">
        <div class="t-meta">Three visual proofs</div>
        <h2 style="font-family:var(--sans),var(--sans-zh);font-weight:200;font-size:min(6.6vw,11.6vh);line-height:.96;letter-spacing:-.035em">[Required] Three proofs, one conclusion</h2>
      </div>
      <div class="swiss-img-grid" data-anim="up">
        <figure class="tile"><div class="frame-img h-26 fit-contain"><img src="images/24-proof-a.png" alt="[Required]"></div><figcaption class="swiss-img-caption"><strong>01</strong><span>[Required] Evidence A</span></figcaption></figure>
        <figure class="tile"><div class="frame-img h-26 fit-contain"><img src="images/24-proof-b.png" alt="[Required]"></div><figcaption class="swiss-img-caption"><strong>02</strong><span>[Required] Evidence B</span></figcaption></figure>
        <figure class="tile"><div class="frame-img h-26 fit-contain swiss-lined"><img src="images/24-proof-c.png" alt="[Required]"></div><figcaption class="swiss-img-caption"><strong>03</strong><span>[Required] Key Evidence</span></figcaption></figure>
      </div>
    </div>
  </div>
</section>
```

---

## Layout Selection Index (Decision Matrix for LLMs)

| Content Intent | Recommended Layout |
|---|---|
| Deck Opening Cover | P1 Cover |
| Chronological Evolution / Vertical Timeline | P2 Vertical Timeline |
| Single Slogan / Chapter Kickoff | P3 Statement / P10 Dot Matrix |
| 6 Parallel Concept Definitions | P4 Six Cells |
| 3-Step Light Workflow | P5 Three Sub-cards |
| 4-Item Data Height Comparison | P6 KPI Tower |
| 5-10 Item Benchmark / Ranking Comparison | P7 H-Bar Chart |
| Before/After / Dual-Track Comparison | P8 Duo Compare |
| Entire Deck Conclusion | P9 Closing Manifesto |
| Multi-Step Linear Workflow (4-7 Steps) | P11 Horizontal Timeline |
| Milestone Conclusion + Ink Banner | P12 Manifesto + Banner |
| 3 Deep Conceptual Pillars | P13 Three Forces Cards |
| Closed-Loop Workflow / Feedback Loop | P14 Loop Diagram |
| 8-12 Item Matrix + Summary Metric | P15 Image Matrix |
| 6 Newsflash Micro-Cards | P16 Multi-card Brief |
| Hierarchical / Concentric Architecture | P17 System Diagram |
| 3 Arguments + Quantitative Proof | P18 Why Now |
| 4 Equal-Weight Modules | P19 Four Cards |
| 4-6 Row Vertical KPI Ledger | P20 Stacked Ledger |
| Product Spec / Benchmark Sheet | P21 Tech Spec |
| Case Study Visual + Grounded Data | P22 Image Hero |
| Location / Route / Residence Relations | S08 + Swiss Map Component |
| Single Image Explaining Argument / Media Split | P23 Swiss Image Split |
| 2-3 Image / Screenshot Evidence Chain | P24 Swiss Evidence Grid |

---

## Layout Selection P0 Rule: Content Data Structure Must Match Layout Shape

> This is the **most common pitfall** when building decks. Each layout has a fixed structural "shape"—you must examine the content first, then select the layout. **Never pick a layout first and fabricate content to force-fit it.**

| Content Type | Must Use | Strictly Forbidden |
|---|---|---|
| Authentic quantitative data (percentages/numbers) | P6 KPI Tower / P7 H-Bar / P20 Ledger / P21 Tech Spec | P3 / P4 / P10 / P13 (non-data layouts) |
| Non-numerical, pure qualitative assertions | P3 / P10 Statement / P12 / P13 / P19 | ⚠️ **P7 H-Bar / P6 KPI Tower** (fabricated metrics destroy credibility) |
| 4 Equivalent Items | P19 Four Cards / P6 (if metrics exist) | Never force-expand to 6 to use P4 |
| 6 Equivalent Items | P4 Six Cells / P16 Brief | Never force-compress to 4 to use P19 |
| 3 Equivalent Items | P5 Sub-cards / P13 Three Forces | |
| Before / After | P8 Duo Compare (must be exactly 2 items) | |
| Location / Route / Geographic Relations | S08 + Swiss Map Component | Generic S04/S16 card lists |
| Closed-Loop Architecture | P14 Loop Diagram | P11 Horizontal Timeline (linear ≠ loop) |
| 3 Concentric Layers | P17 System Diagram | |
| Chronological Evolution (with metrics) | P2 Vertical Timeline | |
| Multi-Step Linear Workflow (no metrics) | P11 Horizontal Timeline | |
| 8-12 Homogeneous Items | P15 Image Matrix | |
| Deck Conclusion | P9 Closing (strictly once per deck) | |
| 1 Core Image + Explanation | P23 Swiss Image Split | P22 (unless image is hero and has 3 KPIs) |
| 2-3 Homogeneous Images | P24 Evidence Grid | P4 / P16 (text cards, not image evidence) |

**Pitfall Example**: Using P7 H-Bar Chart to display conceptual features like "Autocomplete / Real-time Collaboration / Autonomous Agents" with fabricated scores like 96/88/78 → **Untrustworthy data, abusive layout mismatch**. This content belongs in P2 (if chronological) or P3 Statement (if an assertion).

---

## Common Mistakes (P0 Checklist)

1. ❌ Adding `border-radius` to cards → ✅ Must have sharp 90-degree corners
2. ❌ Adding borders on top of `.card-accent` → ✅ Card fill types are mutually exclusive
3. ❌ Drawing custom inline SVG icons → ✅ Use `lucide` online icon library with geometric style
4. ❌ Aligning timeline dots with grid `justify-self` → ✅ Fixed 12px axis column + absolute positioned dot
5. ❌ Uncapped large font sizes (`13vw`) → ✅ Always apply `min(Xvw, Yvh)` dual constraints
6. ❌ Cloned slides in ESC overview cannot see animated content → ✅ Add visibility override CSS to cloned slides
7. ❌ Applying the same generic fade-up recipe across all slides → ✅ Unique semantic recipe per slide coupled to graphic structure
8. ❌ Spacing between title and cards < 5vh → ✅ Section-level titles require at least 9vh buffer
9. ❌ 9px circular decorative dots → ✅ 8×8 square markers / monospace `t-meta` labels
10. ❌ Decorative elements overflowing slide boundaries → ✅ Strictly contained within grid boundaries
