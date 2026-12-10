# Component Reference · Components

This is the component reference manual for `guizang-ppt-skill`. All CSS styles are pre-defined in `template.html`; this guide explains visual appearance and practical usage.

## Table of Contents

- [Base Slide Shell](#base-slide-shell)
- [Typography](#typography)
- [Chrome & Foot](#chrome--foot)
- [Callout Quote Box](#callout-quote-box)
- [Stat Number Matrix](#stat-number-matrix)
- [Platform Card](#platform-card)
- [Rowline Table Row](#rowline-table-row)
- [Pillar Column Card](#pillar-column-card)
- [Tag & Kicker](#tag--kicker)
- [Figure Image Frame](#figure-image-frame)
- [Icons](#icons)
- [Ghost Giant Background Text](#ghost-giant-background-text)
- [Highlight Marker](#highlight-marker)
- [Motion Animation System](#motion-animation-system)

---

## Base Slide Shell

Every slide is a `<section class="slide ...">`. It must declare the `data-theme` attribute (`light` or `dark`), which JavaScript uses to transition background shaders during slide changes.

```html
<section class="slide light" data-theme="light">   <!-- Light slide -->
<section class="slide dark" data-theme="dark">     <!-- Dark slide -->
<section class="slide light hero" data-theme="light">  <!-- Hero slide: Light + subtle mask revealing WebGL -->
<section class="slide dark hero" data-theme="dark">    <!-- Hero slide: Dark + subtle mask -->
```

**Light vs Dark Usage: Alternate themes**, switching every 2-3 slides to avoid more than 3 consecutive slides of the same tone. During navigation, the WebGL background smoothly cross-fades between corresponding shaders.

**Hero Class Usage**: Apply exclusively to visually prominent slides (Cover, Core Statement, Section Transition, Closing). Adding `hero` lowers the overlay mask opacity to 12-16%, revealing the dynamic WebGL canvas behind. Keep text minimal on hero slides.

---

## Typography

Typography hierarchy is the most critical rule of this template. Never mix functional font roles.

| Class | Purpose | Font Family |
|---|---|---|
| `.display` | Ultra-large English headline (Hero slide) | Playfair Display 700, 11vw |
| `.display-zh` | Ultra-large Chinese/local headline | Noto Serif SC 700, 7.8vw |
| `.h1-zh` | Primary slide title | Noto Serif SC 700, 4.6vw |
| `.h2-zh` | Section subtitle | Noto Serif SC 600, 3.2vw |
| `.h3-zh` | Pipeline step heading | Noto Serif SC 500, 1.9vw |
| `.lead` | Lead paragraph (larger than body) | Noto Serif SC 400, 1.9vw |
| `.body-zh` | **Body / descriptions (sans-serif)** | Noto Sans SC 400, 1.22vw |
| `.body-serif` | Body text (serif variant) | Noto Serif SC 400, 1.3vw |
| `.kicker` | Section kicker (above title) | IBM Plex Mono, 12px uppercase |
| `.meta` | Meta information tags | IBM Plex Mono, 0.88vw uppercase |
| `.big-num` | Giant stat number | Playfair Display 800, 10vw |
| `.mid-num` | Medium stat number | Playfair Display 700, 5.5vw |

**Core Principles**:
- **Serif** (`serif-zh` / `serif-en`): Titles, key statements, numbers — used for "visual weight & accent"
- **Sans-serif** (`sans-zh`): Body descriptions, multi-line reading content — used for "information density & legibility"
- **Monospace** (`mono`): Kicker, meta tags, footer badges — used for "decorative rhythm & precision"

**Emphasis Techniques**:
- `<em class="en">English Word</em>` — Renders terms in italic Playfair Display (editorial look)
- `<em style="opacity:.65">trailing phrase</em>` — Fades out trailing title words to establish cadence

---

## Chrome & Foot

Header and footer meta bars on every slide. Almost all slides must include both.

```html
<div class="chrome">
  <div class="left">
    <span>Act I · Hard Data</span>
    <span class="sep"></span>
    <span>Act I</span>
  </div>
  <div class="right"><span>02 / 27</span></div>
</div>

<!-- ... Slide Body ... -->

<div class="foot">
  <div class="title">Project Name · CodePilot　|　github.com/codepilot</div>
  <div>Act I · Dev Numbers</div>
</div>
```

**Rules**:
- `chrome.right` always holds slide numbers `NN / TOTAL` (TOTAL is total slide count)
- `foot.title` contains description / source; `foot.right` displays the chapter or act tag
- Together, chrome and foot frame the slide like an editorial magazine spread

---

## Callout Quote Box

Presents key takeaways, powerful thesis statements, or notable quotes.

```html
<div class="callout" style="max-width:80vw">
  <div class="q-big">"Three years ago, building this<br>required a team of ten for an entire year."</div>
  <span class="cite">— An Observer's Assessment</span>
</div>
```

Variants:
- Without citation: Simply omit `<span class="cite">`
- English hero statement: `<em class="en">"Thin Harness, Fat Skills."</em>`
- On hero slides: Wrap with `style="position:relative;z-index:2"` (prevents background mask overlap)

---

## Stat Number Matrix

Displays data metrics, commonly paired with `.grid-6` / `.grid-4`.

```html
<div class="grid-6">
  <div class="stat">
    <span class="m">Duration</span>
    <span class="n">64<em style="font-size:.4em;opacity:.5;font-style:normal"> days</em></span>
    <span class="l">From Day 0 to Present</span>
  </div>
  <!-- ... More stats ... -->
</div>
```

Three-part structure: `.m` monospace tag → `.n` giant digit → `.l` descriptive label. Format units after numbers inside `<em>` scaled to 0.4em with 0.5 opacity.

**Standard Layout Containers**:
- `.grid-6` — 3×2 grid (most common, 6 stats)
- `.grid-4` — 2×2 grid (4 stats)
- `.grid-3` — 3 equal-width columns (3 stats / pillars)

---

## Platform Card

Presents social platforms, distribution channels, and audience counts.

```html
<div class="plat">
  <div class="sub">Weibo</div>
  <div class="name">Weibo</div>
  <div class="nb">289K</div>
</div>
```

Optional 4th line (additional notes):
```html
<div class="body-zh" style="font-size:max(11px,.8vw);opacity:.5;margin-top:.6vh">
  Includes synced feed
</div>
```

**"Also On" Variant** (supplementary channels):
```html
<div class="plat" style="border-top-style:dashed;opacity:.72">
  <div class="sub">Also On</div>
  <div class="body-zh" style="font-weight:600;margin-top:.8vh">
    Bilibili　·　Zhihu
  </div>
</div>
```

---

## Rowline Table Row

List-based structured records, one entry per row.

```html
<div class="rowline">
  <div class="k">CLAUDE.md</div>
  <div class="v">How to operate — behavior rules + workflow preferences + prohibited actions</div>
  <div class="m">EMPLOYEE · HANDBOOK</div>
</div>
```

Three-column structure: `.k` serif keyword · `.v` body description · `.m` monospace label (right-aligned). First and last rowlines automatically receive top/bottom borders.

**2-Column Variant**: Add `style="grid-template-columns:1fr 3fr"` and remove `.m`.

---

## Pillar Column Card

Three-pillar architecture, widely used for parallel concepts.

```html
<div class="grid-3">
  <div class="pillar">
    <div class="ic">01</div>
    <div class="t">Three-tier<br>Doc System</div>
    <div class="d">CLAUDE.md<br>+ Project Knowledge Base<br>+ Guardrail Docs</div>
  </div>
  <!-- ... More pillars ... -->
</div>
```

**Icon Pillar (for high-emphasis slides)**:
```html
<div class="pillar" style="padding:4vh 2vw;border:1px solid currentColor;border-color:rgba(10,10,11,.2)">
  <div class="ic"><i data-lucide="compass" class="ico-lg"></i></div>
  <div class="t">Judgment</div>
  <div class="d">Authority over decisions and trajectory.<br>Trade-offs, taste, and direction.</div>
</div>
```

`.ic` supports step numbers (`01 / 02 / 03` or `A. / B. / C.`) or Lucide icons.

---

## Tag & Kicker

**Kicker** is the uppercase monospace label above the title:
```html
<div class="kicker">Past 64 Days · Engineering Track</div>
<div class="h1-zh">What One Person Built.</div>
```

**Tag** is a bordered badge pill:
```html
<div style="display:flex;gap:1.6vw;flex-wrap:wrap">
  <div class="tag">Wake at 10:00 AM</div>
  <div class="tag">Workout Tue / Thu PM</div>
  <div class="tag">Evenings for series & games</div>
</div>
```

---

## Figure Image Frame

**This component requires strict adherence to avoid common rendering bugs.**

### Base Structure

```html
<figure class="tile">
  <div class="frame-img" style="height:26vh">
    <img src="assets/image-name.png" alt="Description">
  </div>
  <figcaption class="frame-cap">
    <span class="pf">Twitter · X</span>
    <span class="nb">137K</span>
  </figcaption>
</figure>
```

### Critical Constraints

1. **Image grids must use `height:Nvh` fixed heights**, never `aspect-ratio`.
   - Reason: Aspect ratios inside grids easily break parent heights and cause layout collapse.
   - Recommended heights: `.h-16` (mini panel) / `.h-18` (compact bar) / `.h-22` (standard grid) / `.h-26` (featured image) / `.h-28` (large visual).
   - Standalone primary images can use aspect ratio classes: `.r-16x9` / `.r-16x10` / `.r-4x3` / `.r-3x2` / `.r-3x4` / `.r-1x1`.
   - All images within the same group must use the exact same height class; do not mix `25vh` and `21vh`.

2. **`object-position:top center` is pre-set in CSS**, allowing bottom cropping only.
   - Never crop sides or top — this preserves essential header identity information.

3. **Multi-image grids use inline CSS grid instead of `grid-3`**:
   ```html
   <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:1vh 1.2vw">
     <figure class="tile">...</figure>
     <figure class="tile">...</figure>
     <figure class="tile">...</figure>
   </div>
   ```

4. **Aligning images with layouts**: Use `.grid-2-7-5` / `.grid-2-6-6` / `.grid-2-8-4` grid structures to naturally align tops. Do not add `align-self:end`.

5. **Infographics / Screenshot Redesigns**: Add `.fit-contain` to `.frame-img` to prevent clipping diagram text or callouts.

6. **When raw screenshots have irregular ratios**: Follow `screenshot-framing.md` for CleanShot X programmatic framing; redesign with GPT-M 2.0 only when screenshots are excessively narrow/long or require structural simplification.

### Frame Caption Variants

```html
<!-- Standard: Left figure name, right stat -->
<figcaption class="frame-cap">
  <span class="pf">Twitter · X</span>
  <span class="nb">137K</span>
</figcaption>

<!-- Numbered -->
<figcaption class="frame-cap">
  <span class="idx">01</span>
  <span class="pf">AI Polish</span>
  <span>Refine</span>
</figcaption>
```

### Image Placeholders (Design Stage)

Before real visuals are ready, use dashed placeholder slots:
```html
<div class="img-slot r-4x3">  <!-- r-4x3 / r-16x9(default) / r-3x2 / r-1x1 -->
  <span class="plus">+</span>
  <span class="label">GitHub Screenshot Slot</span>
</div>
```

---

## Icons

**Never use emojis**. Use Lucide icons via CDN (pre-loaded in `template.html`).

```html
<i data-lucide="compass" class="ico-lg"></i>     <!-- Large icon (for pillars) -->
<i data-lucide="target" class="ico-md"></i>      <!-- Medium icon (for list items) -->
<i data-lucide="check-circle" class="ico-sm"></i>  <!-- Small icon (for inline use) -->
```

**Common Lucide Icons by Category**:

- Judgment: `compass`, `target`, `crosshair`, `search-check`
- Relationships: `share-2`, `users`, `network`, `link`, `handshake`
- Recognition: `crown`, `gem`, `award`, `star`, `badge-check`
- Process: `workflow`, `route`, `arrow-right-left`, `repeat`
- Metrics: `grid-2x2`, `bar-chart-3`, `trending-up`, `activity`
- Aesthetics: `palette`, `brush`, `eye`, `sparkles`
- Validation: `check-circle`, `x-circle`, `check`, `x`
- Direction: `arrow-right`, `arrow-up-right`, `corner-down-right`

**Inline Icon + Text Pairings**:
```html
<div class="h3-zh" style="display:flex;align-items:center;gap:.8em">
  <i data-lucide="target" class="ico-md"></i>
  Judgment — Deciding What Matters
</div>
```

---

## Ghost Giant Background Text

Serves as subtle decorative ambient typography with ultra-low opacity.

```html
<div class="ghost" style="right:-6vw;top:-8vh">BUT</div>
<div class="ghost" style="left:-8vw;bottom:-18vh;font-style:italic">Harness</div>
```

- Font size 34vw, opacity 0.06
- Standard positioning: `right:-6vw;top:-8vh` (overflow top-right) / `left:-8vw;bottom:-18vh` (overflow bottom-left)
- Content: English words or numbers (Chapter index 01/02/03, keywords BUT/NOW/HERE)

**Note**: In slides with ghost typography, assign `position:relative;z-index:2` to foreground elements.

---

## Highlight Marker

Inline highlighter underline effect:

```html
<span class="hi">Not</span>
<span class="hi">A One-off Spike</span>
```

Generates a translucent highlight bar beneath text. Light themes use dark tints; dark themes use bright tints (handled by CSS).

**Best Practice**: Limit to 1-3 critical keywords per slide; avoid large paragraph highlights.

---

## Motion Animation System

Page transition and entrance animations are enabled by default, powered by Motion One (~4KB lightweight animation library).

### Loading Mechanism

The module script in `assets/template.html` attempts to load local `assets/motion.min.js`, falling back to jsDelivr CDN. If both fail, it forces all `[data-anim]` elements to `opacity:1`, ensuring presentations remain fully legible offline.

```js
// Core loader in template (no modification needed)
let motion;
try { motion = await import('./assets/motion.min.js'); }
catch(e1) {
  try { motion = await import('https://cdn.jsdelivr.net/npm/motion@11.11.17/+esm'); }
  catch(e2) {
    document.querySelectorAll('[data-anim]').forEach(el=>{el.style.opacity='1';el.style.transform='none'});
  }
}
```

### Data-Attribute Driven

Simply add two types of HTML attributes:

```html
<!-- 1. Select recipe on section (optional; defaults to cascade / hero automatically) -->
<section class="slide light" data-animate="quote">

<!-- 2. Add data-anim on elements needing entrance (options: left/right/line/step/divider) -->
<h1 class="h-xl" data-anim>Main Headline</h1>
<div class="stat-card" data-anim>...</div>
<div data-anim="left">Left column content</div>
<span data-anim="line" style="display:block">Quote line one</span>
```

### 5 Animation Recipes

| Recipe | Trigger | Behavior | Representative Layout |
|---|---|---|---|
| `cascade` (default) | Default when omitting `data-animate` | Staggered fade-in across all `data-anim` elements, 75ms/step | Layout 3 / 4 / 5 / 10 |
| `hero` | Automatically applied to `.hero` slides | Slower, cinematic stagger, 160ms/step | Layout 1 / 2 / 7 |
| `quote` | `data-animate="quote"` | Intro elements appear first, lines with `data-anim="line"` reveal sentence by sentence at 550ms intervals | Layout 8 |
| `directional` | `data-animate="directional"` | `data-anim="left"` slides from left → divider → `data-anim="right"` slides from right | Layout 9 |
| `pipeline` | `data-animate="pipeline"` | Steps stay at 15% opacity; pressing → / spacebar / scroll lights them up sequentially, unlocking next slide on final step | Layout 6 |

### Slide Recipe Decision Tree

1. **Is it a `.hero` slide?** → No attribute needed; automatically uses `hero`
2. **Is it a quote / thesis slide?** → `data-animate="quote"`, each sentence marked `<span data-anim="line" style="display:block">`
3. **Is it a Before/After comparison?** → `data-animate="directional"`, left column `data-anim="left"`, right column `data-anim="right"`
4. **Is it a multi-step pipeline walkthrough?** → `data-animate="pipeline"`, each step marked `data-anim="step"`
5. **All other body slides** → Omit attribute; automatically uses `cascade`

### Which Elements Need `data-anim`?

- ✅ Distinct semantic units: kicker / h1 / h-xl / lead / callout / stat-card / figure / tag / rowline
- ✅ Columns in multi-column layouts to fade in sequentially rather than simultaneously
- ❌ Do NOT place on layout containers (`.grid-6` / `.frame`); apply only to leaf nodes
- ❌ Do NOT place on every `<li>`; applying to `<ul>` is sufficient
- ❌ If a slide should display instantly without animation (e.g., transition slides), omit `data-anim` entirely

### Common Troubleshooting

- **Images flash before appearing?** Expected behavior; entrance animations trigger midway through slide transitions (~450ms).
- **Pipeline slides cannot proceed?** Press → to sequentially illuminate each step; navigation to the next slide unlocks after the final step.
- **Content stays hidden statically?** Verify `motion.min.js` exists in `assets/` or check browser console errors.

