# Slide Layout Library (Layouts)

This document contains the 10 most common slide layout skeletons. Each is a complete, copy-pasteable `<section class="slide ...">...</section>` code block; simply replace the copy and images to use.

---

## ⚠️ Pre-flight Guidelines

### A. Class Names Must Match template.html

All classes used in layouts.md (`h-hero` / `h-xl` / `h-sub` / `h-md` / `lead` / `meta-row` / `stat-card` / `stat-label` / `stat-nb` / `stat-unit` / `stat-note` / `pipeline-section` / `pipeline-label` / `pipeline` / `step` / `step-nb` / `step-title` / `step-desc` / `grid-2-7-5` / `grid-2-6-6` / `grid-2-8-4` / `grid-3-3` / `grid-6` / `grid-3` / `grid-4` / `frame` / `frame-img` / `img-cap` / `callout` / `callout-src` / `kicker`) are pre-defined in the `<style>` block of `assets/template.html`.

**Never invent new class names**. If customization is unavoidable, use inline `style="..."`. If unsure whether a class exists, check `template.html`.

### B. Image Aspect Ratio Standards (Crucial)

**Always use standard aspect ratios**; never use raw random ratios like `aspect-ratio: 2592/1798`:

| Scenario | Recommended Ratio | Syntax |
|------|---------|------|
| Left Text Right Image Hero | 16:10 or 4:3 | `.frame-img.r-16x10` or `.frame-img.r-4x3` |
| Image Grid (Multi-image Compare) | Uniform height | `.frame-img.h-22` / `.frame-img.h-26`, no aspect-ratio |
| Small Panel Group | Uniform height | `.frame-img.h-16` / `.frame-img.h-18`, uniform height in group |
| Left Small Image + Right Text | 1:1 or 3:2 | `.frame-img.r-1x1` or `.frame-img.r-3x2` |
| Full-bleed Primary Visual | 16:9 | `.frame-img.r-16x9` |
| Infographic / Screenshot Redesign | 16:9 or 16:10 | `.frame-img.r-16x9.fit-contain` or `.frame-img.r-16x10.fit-contain` |
| Image-Text Mixed Thumbnail | 3:2 or 3:4 | `.frame-img.r-3x2` or `.frame-img.r-3x4` |

Images must be wrapped inside `<figure class="frame-img">`. By default, photos receive `object-fit:cover + object-position:top center`, cropping only the bottom while preserving top/left/right boundaries. Infographics and screenshot redesigns must include `.fit-contain` to prevent clipping text and annotations.

### B2. Vertical Alignment of Images & Content

Images should align naturally with body content zones rather than sticking directly to the top edge of oversized headlines, especially on left-text right-image slides:

- If the left column contains kicker + main title + body + callout, right-column images typically start at body text level; apply `style="margin-top:7vh"` to `9vh` on the image
- For infographics or UI contextual mockups, align with the first line of body text or explanatory copy rather than the top of giant display titles
- If a screenshot/UI mockup becomes excessively long horizontally, avoid stretching it to full width; use an ultra-wide asset or split into 2-3 localized panels
- Multi-image panels must use the identical height class; do not mix `h-16` / `h-22` or custom heights

### B3. Spacing Between Titles & Body Content

- Two-tier slides (top title + lower body copy / quote / chart) must provide distinct breathing room, recommended `margin-top:6vh` to `8vh`
- Centered headline slides must place main titles in the horizontal center using `.center` or `text-align:center; margin-inline:auto`
- Complex slides (main title + subtitle + details) should stratify titles and content; lower content should utilize left/right justified grids or rowlines rather than stacking along a single centerline

### C. Image Positioning Rules (Prevent Bottom Overflows & Footer Collisions)

**Common Pitfalls to Avoid**:
- Using `align-self:end` in non-grid containers: `align-self` has no effect outside flex/grid, causing images to fall to document bottom
- Using `position:absolute + bottom:0` to pin images: overlaps bottom `.foot` and `#nav` dots
- Specifying only `height:Nvh` without `max-height` on single images: overflows viewports on low-resolution displays

**Best Practices**:
- Mixed image/text slides **must use `.frame.grid-2-7-5`** (or `.grid-2-6-6` / `.grid-2-8-4`) grid structures
- Grid containers default to `align-items:start` (pre-configured in template), allowing images to snap to cell tops naturally
- If an image must visually align with a left-column callout at bottom: **use flex column + `justify-content:space-between` on the left column** (allowing the callout to anchor to the bottom of the left column) while **keeping the right-column figure at `align-items:start`**, without adding `align-self:end`
- Add inline `style="padding-top:6vh"` on parent grid containers to provide breathing space below title zones

### D. Theme Colors & Cadence

- Select one theme color palette from the 5 presets in `references/themes.md`; custom hex codes are prohibited
- Theme cadence (assigning `light` / `dark` / `hero light` / `hero dark` per slide) follows strict rules below; read before generating
- Decide both before selecting slide layouts to avoid rework

### E. Animation System (Enabled by Default · Powered by Motion One)

**Core Mechanism**: The module script at the bottom of `template.html` triggers entrance animations upon slide navigation. Elements with `data-anim` start hidden and fade in sequentially via Motion One when the slide becomes active.

**Animation Strategy**: Add `data-animate="<recipe>"` on `<section>` to select animation style; add `data-anim` (with optional attributes like `left` / `right` / `line` / `step`) to elements needing entrance animations.

| Recipe | Usage | Best Fit Layout |
|---|---|---|
| Default (`cascade`) | Omit attribute; automatic cascade fade-in | Most body slides (Layout 3 / 4 / 5 / 10) |
| `hero` | Automatically active on `.hero` slides; slower, cinematic cadence | Layout 1 / 2 / 7 (All hero slides) |
| `quote` | Line-by-line reveal at 550ms intervals | Layout 8 Big Quote |
| `directional` | Left slide-in → divider → Right slide-in for contrasts | Layout 9 Before / After |
| `pipeline` | Manual progression via → / spacebar / scroll | Layout 6 Pipeline |

**Fallback Guarantee**: If `motion.min.js` fails to load locally and via CDN, the script forces all `data-anim` elements to `opacity:1`, ensuring presentations remain fully legible.

**Slides Without Animation**: To disable animation on a specific slide (e.g. transition slides), omit `data-anim` entirely—Motion One only targets marked elements.

---

## 0. Base Structure (Identical Across All Slides)

```html
<section class="slide [light|dark|hero light|hero dark]">
  <div class="chrome">
    <div>Context Label · Sublabel</div>
    <div>ACT · Slide Number / Total</div>
  </div>
  <!-- Main Content -->
  <div class="foot">
    <div>Slide Description · Page Description</div>
    <div>— · —</div>
  </div>
</section>
```

- Non-hero slides should declare `light` or `dark` theme; hero slides declare `hero light` or `hero dark` (participates in WebGL shader interpolation)
- `chrome` and `foot` are optional but recommended metadata bars framing the slide
- **Hero slides serve as Chapter Covers / Openers / Closings / Transitions**; non-hero slides serve as body content

### ⚠️ Never Write the Same Sentence in Chrome and Kicker

This is the most common copy redundancy error. They serve completely different semantic roles:

| Placement | Role | Nature of Content | Example |
|---|---|---|---|
| `.chrome` Top Left | **Magazine Header / Nav Metadata** | Stable category or section label, reusable across slides | "Act II · Workflow" / "Data · Result" / "lukew.com · 2026.04" |
| `.chrome` Top Right | **Slide # + Act #** | Fixed numbering format | "Act II · 15 / 25" |
| `.kicker` | **Unique Slide Hook / Subheading** | Prefix above the main headline, unique to each slide | "BUT" / "What One Person Built." / "Phase 01 · Design Phase" |

**Bad Example**: Writing "Design First" in chrome and "Phase 01 · Design First" in kicker—redundant copy that sounds machine-generated.

**Correct Approach**: Chrome is a **section badge** (stable, reusable across slides); kicker is the **slide hook** (concise, dramatic). They complement each other rather than restate one another.

### ⚠️ Theme Cadence Planning (Mandatory Pre-generation Step)

**Core Mechanism**: Every slide `<section>` must include one of `light` / `dark` / `hero light` / `hero dark`. JS uses this class to determine whether `body` receives `light-bg`, switching the active WebGL canvas. Omitting themes or using custom names causes fallback rendering glitches.

#### Default Themes by Layout

| Layout | Default Theme | Rationale |
|---|---|---|
| 1. Hero Cover | `hero dark` | Opening ceremony, strong visual impact |
| 2. Act Divider | `hero dark` & `hero light` **must alternate** | Rhythmic breathing |
| 3. Big Numbers Grid | `light` | Data legible on paper-white; occasional `dark` |
| 4. Left Text Right Image | **`light` / `dark` alternate** | Core narrative cadence |
| 5. Image Grid | `light` | Screenshots require bright backgrounds |
| 6. Pipeline | `light` | Workflows require clarity |
| 7. Hero Question | `hero dark` | Dramatic suspense default |
| 8. Big Quote | **`dark` preferred**, occasional `light` | Statement punch requires dark background |
| 9. Comparison | `light` | Dual columns require clean contrast |
| 10. Image-Text Mixed | **`light` / `dark` alternate** | Rhythmic variation |

#### Hard Rules for Cadence (Self-check with Grep)

- ❌ **Prohibit** 3 or more consecutive slides with the identical theme (including consecutive light or dark runs)
- ❌ **Prohibit** decks with 8+ slides lacking at least 1 `hero dark` + 1 `hero light`
- ❌ **Prohibit** entire decks containing only `light` body slides without any `dark` slides—it feels monotone and flat
- ✅ **Recommend** inserting 1 hero slide every 3-4 slides (Cover, Divider, Question, Big Quote)

#### 8-Slide Rhythm Template (Ready to Use)

| Slide | Theme | Layout | Notes |
|---|---|---|---|
| 1 | `hero dark` | Hero Cover | Opener |
| 2 | `light` | Big Numbers | Hard data punch |
| 3 | `dark` | Left Text Right Image | Twist / Story |
| 4 | `light` | Pipeline | Process walkthrough |
| 5 | `hero light` | Act Divider | Breathing space |
| 6 | `dark` | Left Text Right Image or Big Quote | Deep dive |
| 7 | `hero dark` | Hero Question | Climax & suspense |
| 8 | `light` | Big Quote / Closing | Takeaway & conclusion |

**Align this table first before writing slides**. Skipping planning results in all-light decks.

---

## Layout 1: Opening Cover (Hero Cover)

```html
<section class="slide hero dark">
  <div class="chrome">
    <div>A Talk · 2026.04.22</div>
    <div>Vol.01</div>
  </div>
  <div class="frame" style="display:grid; gap:4vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>Exclusive Session · Jigang Li</div>
    <h1 class="h-hero" data-anim>Company of One</h1>
    <h2 class="h-sub" data-anim>Organizations Folded by AI</h2>
    <p class="lead" style="max-width:60vw" data-anim>
      An AI creator — producing 110,000 lines of code in 64 days, continuously publishing across 9 platforms, with daily life rhythm barely changed.
    </p>
    <div class="meta-row" data-anim>
      <span>Guizang</span><span>·</span><span>Independent Creator / Author of CodePilot</span>
    </div>
  </div>
  <div class="foot">
    <div>A Keynote on AI · Organizations · Individuals</div>
    <div>— 2026 —</div>
  </div>
</section>
```

**Key Points**:
- Use `hero dark` to let the WebGL background show through across most areas
- `h-hero` is the largest font size (10vw), used here as the primary visual headline
- Use `min-height:80vh + align-content:center` to vertically center the entire content
- No need to include slide numbers in `.chrome`; the cover slide stands on its own

---

## Layout 2: Act Divider

```html
<section class="slide hero light">
  <div class="chrome">
    <div>Act I · Hard Data</div>
    <div>Act I · 01 / 25</div>
  </div>
  <div class="frame" style="display:grid; gap:6vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>Act I</div>
    <h1 class="h-hero" style="font-size:8.5vw" data-anim>Hard Data</h1>
    <p class="lead" style="max-width:55vw" data-anim>
      First the numbers, then the methodology.
    </p>
  </div>
  <div class="foot">
    <div>Act I Prologue</div>
    <div>— · —</div>
  </div>
</section>
```

**Key Points**:
- Ultra-minimalist: kicker + main headline + single-line quote
- Alternate `hero light` / `hero dark` between chapter dividers to maintain rhythm
- `h-hero` font size can scale from 10vw to 8.5vw depending on phrase length

---

## Layout 3: Big Numbers Grid (Big Numbers Grid)

```html
<section class="slide light">
  <div class="chrome">
    <div>Past 64 Days · Engineering Track</div>
    <div>Act I / Dev · 02 / 25</div>
  </div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>What One Person Built.</div>
    <h2 class="h-xl" data-anim>Past 64 Days</h2>
    <p class="lead" style="margin-bottom:2vh" data-anim>From Day 0 to open-sourcing CodePilot.</p>

    <div class="grid-6" style="margin-top:2vh">
      <div class="stat-card" data-anim>
        <div class="stat-label">Duration</div>
        <div class="stat-nb">64 <span class="stat-unit">days</span></div>
        <div class="stat-note">From Day 0 to Present</div>
      </div>
      <div class="stat-card" data-anim>
        <div class="stat-label">Lines of Code</div>
        <div class="stat-nb">110K+</div>
        <div class="stat-note">Shipped 110K+ lines solo</div>
      </div>
      <div class="stat-card" data-anim>
        <div class="stat-label">GitHub Stars</div>
        <div class="stat-nb">5,166</div>
        <div class="stat-note">Single open source repo</div>
      </div>
      <div class="stat-card" data-anim>
        <div class="stat-label">Downloads</div>
        <div class="stat-nb">41K+</div>
        <div class="stat-note">Installed on tens of thousands of machines</div>
      </div>
      <div class="stat-card" data-anim>
        <div class="stat-label">AI Providers</div>
        <div class="stat-nb">19</div>
        <div class="stat-note">Cross-platform integration</div>
      </div>
      <div class="stat-card" data-anim>
        <div class="stat-label">Commits</div>
        <div class="stat-nb">608+</div>
        <div class="stat-note">Zero external contributors</div>
      </div>
    </div>
  </div>
  <div class="foot">
    <div>Project · CodePilot　|　github.com/codepilot</div>
    <div>Act I · Dev Numbers</div>
  </div>
</section>
```

**Key Points**:
- 3×2 or 4×2 grids are the most stable (see `.grid-6`)
- Standard `stat-card` structure: label (small English) → nb (large number) → note (annotation)
- Numbers should be 2-3 characters where possible; use K / M suffixes
- **Do not increase spacing**: Default `padding-top:3vh` + lead `margin-bottom:2vh` + grid `margin-top:2vh` is the tested ceiling to avoid crowding the footer on 16:9 screens; reduce cards if more content is needed rather than shrinking footer room

---

## Layout 4: Left Text Right Image (Quote + Image)

```html
<section class="slide light">
  <div class="chrome">
    <div>The Twist · Identity</div>
    <div>03 / 25</div>
  </div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <!-- Left Column: Title + Body + Callout, flex column anchors callout to bottom -->
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>BUT</div>
        <h2 class="h-xl" style="white-space:nowrap; font-size:7.2vw" data-anim>
          I am not a programmer.
        </h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          Never wrote a line of code after college. Spent the last decade in UI design and AI visual effects.
        </p>
      </div>
      <div class="callout" data-anim>
        "Three years ago, building this<br>
        required a team of ten for an entire year."
        <div class="callout-src">— An Observer's Assessment</div>
      </div>
    </div>
    <!-- Right Column: Standard 16:10 ratio + max-height; never add align-self:end -->
    <figure class="frame-img r-16x10" data-anim>
      <img src="images/codepilot.png" alt="CodePilot Product Screenshot">
      <figcaption class="img-cap">CodePilot · Product Screenshot</figcaption>
    </figure>
  </div>
  <div class="foot">
    <div>Page 03 · I Am Not a Programmer</div>
    <div>— · —</div>
  </div>
</section>
```

**Key Points**:
- Use `grid-2-7-5` (left 7 cols, right 5 cols); `align-items:start` is pre-set in template
- **Left column** uses flex column + `justify-content:space-between`: headline at top, callout anchored to bottom
- **Right-column image**: **Never add `align-self:end`**, which causes images to drop to cell bottoms and collide with browser UI
- Images must declare **standard ratio classes `.r-16x10` or `.r-4x3`**, never raw arbitrary image dimensions

---

## Layout 5: Image Grid (Multi-image Compare)

```html
<section class="slide light">
  <div class="chrome">
    <div>Platform Audience Proof</div>
    <div>Act I / Ops · 05 / 27</div>
  </div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>Proof · Audience Validation</div>
    <h2 class="h-xl" data-anim>10 Platforms · 6 Captures</h2>

    <div class="grid-3-3" style="margin-top:3vh">
      <figure class="frame-img" style="height:26vh" data-anim>
        <img src="images/weibo.png" alt="Weibo 289K">
        <figcaption class="img-cap">Weibo · 289K</figcaption>
      </figure>
      <figure class="frame-img" style="height:26vh" data-anim>
        <img src="images/twitter.png" alt="Twitter 137K">
        <figcaption class="img-cap">Twitter · 137K</figcaption>
      </figure>
      <figure class="frame-img" style="height:26vh" data-anim>
        <img src="images/wechat.png" alt="WeChat 96K">
        <figcaption class="img-cap">WeChat · 96K</figcaption>
      </figure>
      <figure class="frame-img" style="height:26vh" data-anim>
        <img src="images/jike.png" alt="Jike 26K">
        <figcaption class="img-cap">Jike · 26K</figcaption>
      </figure>
      <figure class="frame-img" style="height:26vh" data-anim>
        <img src="images/xhs.png" alt="RED 19K">
        <figcaption class="img-cap">RED · 19K</figcaption>
      </figure>
      <figure class="frame-img" style="height:26vh" data-anim>
        <img src="images/douyin.png" alt="Douyin 10K">
        <figcaption class="img-cap">Douyin · 10K</figcaption>
      </figure>
    </div>
  </div>
  <div class="foot">
    <div>Captured · 2026.04</div>
    <div>Page 05 · Audience Validation</div>
  </div>
</section>
```

**Key Points**:
- Crucial: Every `frame-img` must set fixed `height:NNvh` (never `aspect-ratio`) to prevent grid collapse
- Images apply `object-fit:cover + object-position:top` automatically, cropping only bottom
- **In-frame Captions**: `figcaption.img-cap` sits inside the fixed-height frame bottom, taking no extra outer height; image display height ≈ NNvh − 4vh
- Use `.grid-3-3` (3×2) or `.grid-3` (3×1)
- For 3×2 two-row layouts with captions, `height:26vh` is the tested upper limit without crowding footers; reduce to `22vh` for longer titles

---

## Layout 6: Pipeline Workflow (Pipeline)

```html
<section class="slide light" data-animate="pipeline">
  <div class="chrome">
    <div>Workflow Architecture</div>
    <div>Act II · 15 / 27</div>
  </div>
  <div class="frame">
    <div class="kicker">Pipeline · Workflows</div>
    <h2 class="h-xl">Two Production Pipelines</h2>

    <!-- Group 1: Text Pipeline -->
    <div class="pipeline-section">
      <div class="pipeline-label">Text Pipeline</div>
      <div class="pipeline">
        <div class="step" data-anim="step">
          <div class="step-nb">01</div>
          <div class="step-title">Draft</div>
          <div class="step-desc">AI drafts initial outline</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">02</div>
          <div class="step-title">Polish</div>
          <div class="step-desc">AI refines tone & voice</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">03</div>
          <div class="step-title">Morph</div>
          <div class="step-desc">AI transforms for platforms</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">04</div>
          <div class="step-title">Illustrate</div>
          <div class="step-desc">AI generates infographics</div>
        </div>
        <div class="step" data-anim="step">
          <div class="step-nb">05</div>
          <div class="step-title">Distribute</div>
          <div class="step-desc">One-click multi-channel push</div>
        </div>
      </div>
    </div>

    <!-- Group 2: Video Pipeline -->
    <div class="pipeline-section">
      <div class="pipeline-label">Video & Visual Pipeline</div>
      <div class="pipeline">
        <div class="step" data-anim="step">
          <div class="step-nb">06</div>
          <div class="step-title">Cut</div>
          <div class="step-desc">AI automates rough cut</div>
        </div>
        <div class="step        </div>
      </div>
    </div>
  </div>
  <div class="foot">
    <div>Page 15 · Content Engine</div>
    <div>Workflow</div>
  </div>
</section>
```

**Key Points**:
- Group with `.pipeline-section` and title with `.pipeline-label`
- Separate groups with 3.6vh vertical margin + fine top border (pre-set in CSS)
- Each step follows a consistent nb → title → desc structure
- Best kept to ≤ 5 steps per row; split into a second pipeline when exceeding 5
- **Animation**: `<section>` receives `data-animate="pipeline"`, each `.step` receives `data-anim="step"`. Steps default to `opacity:.15`; pressing → / spacebar / scroll sequentially lights up one step at a time; **navigation to the next slide only unlocks after all steps illuminate**, creating interactive presentation pacing

---

## Layout 7: Climax / Suspense (Hero Question)

```html
<section class="slide hero dark">
  <div class="chrome">
    <div>A Question for You</div>
    <div>24 / 27</div>
  </div>
  <div class="frame" style="display:grid; gap:8vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>The Question</div>
    <h1 class="h-hero" style="font-size:7vw; line-height:1.15">
      <span data-anim style="display:block">In your organization,</span>
      <span data-anim style="display:block">which roles were never meant</span>
      <span data-anim style="display:block">to be done by humans?</span>
    </h1>
    <p class="lead" style="max-width:50vw" data-anim>
      This is not a technology problem; it is an architectural problem.
    </p>
  </div>
  <div class="foot">
    <div>Page 24 · The Question</div>
    <div>— · —</div>
  </div>
</section>
```

**Key Points**:
- Hero slides thrive on whitespace; feature only one focal question
- Adjust `h-hero` font size to fit length (7vw for 3 lines, 10vw for 1 line)
- Use manual `<br>` or separate block spans to break lines at natural semantic boundaries
- Conclude with a single `lead` sentence delivering the takeaway

---

## Layout 8: Big Quote (Big Quote · Serif Statement)

```html
<section class="slide light" data-animate="quote">
  <div class="chrome">
    <div>The Takeaway · Core Thesis</div>
    <div>18 / 25</div>
  </div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>Quote · Takeaway</div>
    <blockquote style="font-family:var(--serif-zh); font-weight:700; font-size:5.8vw; line-height:1.2; letter-spacing:-.01em; max-width:72vw">
      <span data-anim="line" style="display:block">"Without the handoff,</span>
      <span data-anim="line" style="display:block">everyone builds."</span>
    </blockquote>
    <p class="lead" style="max-width:55vw; opacity:.65" data-anim>
      Without the handoff, everyone builds.<br>
      And that makes all the difference.
    </p>
    <div class="meta-row" data-anim>
      <span>— Luke Wroblewski</span><span>·</span><span>2026.04.16</span>
    </div>
  </div>
  <div class="foot">
    <div>Page 18 · Core Thesis</div>
    <div>— · —</div>
  </div>
</section>
```

**Key Points**:
- Dedicated whitespace framing a single powerful quote + attribution
- Scale `<blockquote>` with inline styles (5-6vw); avoid `h-hero` (reserved for slide headlines)
- Follow with supporting English translation or subtitle (`lead · opacity:.65`) to create hierarchy
- Pair with `meta-row` for attribution · date

---

## Layout 9: Comparison (A vs B · Old vs New)

```html
<section class="slide light" data-animate="directional">
  <div class="chrome">
    <div>Old vs New · The Shift</div>
    <div>12 / 25</div>
  </div>
  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>Before / After · Paradigm Shift</div>
    <h2 class="h-xl" style="margin-bottom:4vh" data-anim>From Handoff to Co-creation</h2>

    <div class="grid-2-6-6" style="gap:5vw 4vh">
      <!-- Left Column: Old -->
      <div data-anim="left" style="padding:3vh 2vw; border-left:3px solid currentColor; opacity:.55">
        <div class="kicker" style="opacity:.9">Before · Legacy Model</div>
        <h3 class="h-md" style="margin-top:2vh">Design → Dev → Handoff</h3>
        <ul style="margin-top:3vh; padding-left:1.2em; display:flex; flex-direction:column; gap:1.4vh; font-family:var(--sans-zh); font-size:max(14px,1.1vw); line-height:1.55">
          <li>Designers produce static Figma comps</li>
          <li>Developers manually translate pixels</li>
          <li>Repetitive PR reviews and alignment</li>
          <li>Non-engineers cannot touch production code</li>
        </ul>
      </div>
      <!-- Right Column: New -->
      <div data-anim="right" style="padding:3vh 2vw; border-left:3px solid currentColor">
        <div class="kicker" style="opacity:.9">After · Modern Model</div>
        <h3 class="h-md" style="margin-top:2vh">Shared Tooling · Parallel · Co-building</h3>
        <ul style="margin-top:3vh; padding-left:1.2em; display:flex; flex-direction:column; gap:1.4vh; font-family:var(--sans-zh); font-size:max(14px,1.1vw); line-height:1.55">
          <li>Three disciplines collaborating in Intent</li>
          <li>agents.md serves as shared context</li>
          <li>Agents handle alignment, conflict, and motion</li>
          <li>Anyone safely contributes code</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="foot">
    <div>Page 12 · Paradigm Shift</div>
    <div>Before / After</div>
  </div>
</section>
```

**Key Points**:
- Use `.grid-2-6-6` (1:1) to split screen equally
- Left column uses `opacity:.55` for "Legacy" visual de-emphasis; right column uses full brightness for "Modern" highlight
- Both columns use `border-left:3px solid` + `padding-left` for quotation block presence
- Consistent per-column structure: `kicker` → `h-md` → `<ul>` bullet points

---

## Layout 10: Editorial Image-Text (Lead Image + Side Text)

```html
<section class="slide light">
  <div class="chrome">
    <div>Design First · Exploration</div>
    <div>08 / 16</div>
  </div>
  <div class="frame grid-2-8-4" style="padding-top:6vh">
    <!-- Left Column: Rich Body Copy + Callout -->
    <div>
      <div class="kicker" data-anim>Phase 01 · Design Phase</div>
      <h2 class="h-xl" style="margin-top:1vh; margin-bottom:3vh" data-anim>Design First · 2 Weeks</h2>

      <p class="lead" style="margin-bottom:3vh" data-anim>
        Completed visual exploration and design system in Figma: grids, typography, color tokens, and reusable components across multiple desktop and mobile feedback loops.
      </p>

      <p data-anim style="font-family:var(--sans-zh); font-size:max(14px,1.15vw); line-height:1.75; opacity:.78; margin-bottom:2.4vh">
        Within two weeks, visual aesthetics, macro architecture, and directional content stabilized completely. Solid traditional design process—nothing unconventional yet.
      </p>

      <div class="callout" style="margin-top:3vh" data-anim>
        "This phase was pretty standard.<br>Just a solid Web design process."
        <div class="callout-src">— Luke Wroblewski</div>
      </div>
    </div>
    <!-- Right Column: Supporting Visual · Portrait or Square -->
    <figure class="frame-img r-3x4" data-anim>
      <img src="images/figma.png" alt="Figma design system">
      <figcaption class="img-cap">Figma · Design System</figcaption>
    </figure>
  </div>
  <div class="foot">
    <div>Page 08 · Design First</div>
    <div>~2 Weeks</div>
  </div>
</section>

---

## Appendix: Standard Grid Templates

| Class Name | Ratio | Purpose |
|---|---|---|
| `.grid-2-6-6` | 6:6 (1:1) | 50/50 equal split |
| `.grid-2-7-5` | 7:5 | Text-heavy + supporting visual |
| `.grid-2-8-4` | 8:4 (2:1) | Long narrative + small visual/stat |
| `.grid-3` | 1:1:1 | 3 parallel items (cases / screenshots) |
| `.grid-3-3` | 3×2 | 6-card / image matrix |
| `.grid-6` | 3×2 | 6 stat KPI cards |

All grids provide default `gap: 3vw 4vh` (3vw horizontal, 4vh vertical), overrideable inline.

---

## Slide Rhythm Recommendations

For a 25-30 slide keynote, consider this narrative arc:

1. **Hero Cover** (Slide 1)
2. **Act Divider** (Act I opener, hero light or hero dark)
3. **Big Numbers** (Hard data punch)
4. **Quote + Image** (Story hook / personal identity)
5. **Image Grid** (Evidence & proof points)
6. **Hero Question** (Act conclusion & suspense)
7. ... Repeat cadence for Act II and Act III ...
8. **Hero Close** (Closing takeaway or acknowledgments)

Hero slides and non-hero slides should alternate in a **1 : 2-3 ratio**; avoid more than 3 consecutive non-hero slides or 2 consecutive hero slides.
