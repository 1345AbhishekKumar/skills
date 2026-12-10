# Quality Assurance Checklist

## 🔴 P0 · Critical Errors (Must Never Commit)

### 0-P. Presenter Mode Must Be Controllable, Rehearsable, Recoverable, and Free of Note Desynchronization

- Slide navigation controls must follow the fixed sequence `First / Prev / Next / Last`; on the last slide, the final button switches to "Restart". Auto-advance is placed in the top-right status bar.
- `Grid Overview` is placed next to the current slide title; when opened, it replaces the current/next preview panes rather than popping up an abrupt full-screen modal. Clicking a slide returns to preview.
- The right panel displays Title, Slide Purpose, and Draft Speaker Notes in order; toggles in settings use capsule switches, and interval timers use styled plus/minus steppers.
- The audience screen must display its software connection state: `Connecting / Synced / Desynced / Disconnected / Popup Blocked`, with an ever-present "Reopen Audience Window" button.
- Presenters must see Total Time, Slide Time, and Planned / Remaining / Overtime; when `minutes` is missing, display a dash (`—`) rather than guessing.
- When an ad-hoc slide is added without corresponding notes, the UI falls back to `—` rather than displaying "To be added"; the validator must still flag any slide/notes count discrepancy.
- Rehearsal mode records actual per-slide duration, retaining the last 5 sessions locally; it strictly aggregates data and does not perform AI coaching scoring.
- Auto-advance defaults to off, and `minutes` and `autoAdvanceSeconds` must be decoupled; countdowns must pause during overview mode, ink drawing, settings drawer, hidden window, audience pause, or loss of sync.
- Must provide Laser Pointer, Circle Drawing, Clear Annotations, Black Screen, White Screen, and Freeze/Resume; annotation coordinates must be normalized when synchronized to the audience screen.
- Preview iframes load only once on initial setup; subsequent slide navigation syncs via `postMessage`; the next-slide preview on the final slide displays "Presentation Ended" rather than repeating the current slide.
- Exiting presenter mode must handle `bye`: script-opened audience windows close automatically, or display "Presentation Ended" if unable to close; heartbeat timeouts must show "Disconnected" rather than hanging indefinitely on "Desynced".
- Pre-flight checks must verify Audience Screen, Popup Permissions, Fullscreen, Fonts, Images/Videos, and 16:9 Aspect Ratio; it must explicitly clarify that physical display cables cannot be detected programmatically.
- In speaker notes, `section / cue / interaction / delivery / advance / fallback / pronunciation / autoAdvanceSeconds` are optional fields; omit the corresponding UI blocks if not present in the user's outline.
- Every slide must possess a stable, unique `data-slide-id`; `SPEAKER_NOTES` length, sequence, and IDs must match slides 1-to-1.
- Local note edits are persisted by slide ID; slide transitions reset scroll position and display save status.
- Browsers can only confirm software sync with the audience page, not physical HDMI/DisplayPort cable connectivity; on-site visual checks of external monitors remain mandatory.

**Verification**:

```bash
node <SKILL_ROOT>/scripts/validate-presenter-mode.mjs path/to/index.html
```

Close the audience window in the browser to verify state transitions; click "Reopen Audience Window" to confirm recovery to the presenter's current slide. Test embedded grid selection, timers, rehearsal mode, auto-advance pause/resume, laser pointer, circle drawing, clear annotations, black/white screens, freeze mode, settings controls, and pre-flight checks. Shrink the browser window to verify responsiveness: current and next slides remain vertically stacked, both iframes maintain a ~16:9 aspect ratio, and previews never overflow the container.

---

### 0-S. Swiss Locked Mode: Body Slides Must Derive from the Original 22 Pages

**Symptom**: Colors and fonts resemble Swiss style, but titles are centered, images float off-grid, and slide structures diverge entirely from the 22 registered pages.

**Root Cause**: Treating Swiss style as an arbitrary style kit, inventing ad-hoc P23/P24 or custom inline SVGs instead of selecting from the 22 registered layouts.

**Remedy**:
- Read `references/swiss-layout-lock.md` first.
- Body slides must use only `S01-S22`; cover/closing slides must use only `SWISS-COVER-ASCII` / `SWISS-CLOSING-ASCII`.
- Every `<section class="slide">` must declare `data-layout="Sxx"`.
- Run post-generation verification:

```bash
node <SKILL_ROOT>/scripts/validate-swiss-deck.mjs path/to/index.html
```

**Validator Interceptions**:
- Unregistered layouts / Missing `data-layout`
- Experimental P23/P24 structures
- Visible text embedded inside SVGs
- S22 images lacking `s22-hero-21x9` slot binding
- S22 photos using `object-position:top center`

---

### 0-S-2. Swiss Display Headlines Default to Top-Left, Never Centered

**Symptom**: Top headlines sit in the center of the slide like an ad-hoc poster rather than following the Swiss design system.

**Remedy**:
- Except for `S03/S09/S10` statement/split layouts, display headlines must align along the top-left content axis.
- Never place small kickers in a left column and display headlines in a right column (which centers the headline visually).
- If a two-column title + narrative layout is required, copy the original `S11` or `S17` skeleton directly rather than hacking custom `4fr 8fr` grids.

---

### 0-S-3. Swiss Map Slides Must Use S08 Map Component

**Symptom**: Location or geographic slides only render crude SVG outlines without coordinates, relationship cards, zoom/pan controls, or mouse wheel scrolls hijack PPT navigation.

**Remedy**:
- Use `data-layout="S08"`.
- Read `references/swiss-map-component.md` first.
- The right map component must include marker points, connection lines, location cards, and `+` / `-` / `DRAG` controls.
- Disable scroll zoom and drag pan by default; require user interaction with `DRAG` before enabling canvas manipulation.
- Include a static fallback so content remains readable if map CDNs or tile servers fail.

**Verification**:
- `grep -n "data-map-ctrl" index.html`
- `grep -n "maplibregl.Map" index.html`
- Browser test: verify `+` zooms in and `DRAG` toggles to `DRAG ON`.

---

### 0-S-4. Swiss Presentation Font Sizes Must Remain Legible + Adhere to Weight Scale

**Symptom**: Overall slide structure looks correct, but captions, annotations, timelines, KPI notes, and small text become unreadable during projection; or 16px text uses weight 300, rendering it faint and invisible.

**Font Size Minimums**:
- Body paragraphs / primary narrative ≥ `18px`
- Card descriptions / lists / timeline notes / captions ≥ `16px`
- Meta / kickers / mono labels / chart legends ≥ `14px`
- When content overflows, condense copy, split slides, or choose a higher-capacity Sxx layout; never force-fit text using 10/11/12/13px micro-type.

**Font Weight Scale ⭐**:
Swiss style strictly adheres to "Larger is lighter, smaller is bolder":
- ≥ 8vw → weight **200** (ExtraLight)
- 4-7.9vw → weight **200-300**
- 1.8-3.9vw → weight **300-400**
- 1-1.7vw / 16-20px → weight **400-500**
- 13-15px → weight **500-600**
- On any single slide, smaller elements must have font weight ≥ larger elements.
- **Small text around 16px must never use weight 300** (illegible on screen); minimum 400, recommended 500.
- Inside Cover / IKB inverted headlines, emphasized words use `italic + weight 300`, not accent colors.

**Verification**:
- `rg -n "font-size:(10px|11px|12px|13px)|max\((9|10|11|12|13)px" index.html`
- `rg -n "font-weight:(300)" index.html | rg -v "min\(|h-xl|h-hero|h-statement|num-mega|kpi-thin|name-mega|8vw|9vw|1[1-9]vw|cover-|\.multi"` —— Verify weight 300 is not misapplied to small text.
- Inspect in browser at 100% zoom: ensure bottom notes, captions, timeline labels, and card copy are instantly readable.

---

### 0-A. Swiss Canvas Alignment Rules (Mandatory Check for Every Slide · Most Frequent Error)

**Symptom**: `chrome-min` header and footer align to the 5vw border line, but the center body indents inward, breaking bilateral alignment.

**Root Cause**: `.canvas-card` already has `padding:5.6vh 5vw 4.4vh`. Adding `padding:5vh 5vw 4vh` inside the body makes horizontal padding `5vw + 5vw = 10vw`, indenting 5vw deeper than `chrome-min`.

**Remedy**:
- Body container uses `padding:0`, managing vertical rhythm solely via grid `gap`.
- Spacing between `chrome-min` and body is supplied by `.chrome-min{margin-bottom:48px}`; **do not** stack `margin-top` / `padding-top` on the body.
- Split mode exception: `.slide.split .canvas-card{padding:0}`, where both `.half` panes manage their own `padding:5.6vh 3.6vw 4.4vh`.

```html
<!-- ❌ WRONG: Body indented by extra 5vw, misaligned -->
<div class="canvas-card">
  <div class="chrome-min">...</div>
  <div style="flex:1;padding:5vh 5vw 4vh;...">Body</div>
</div>
<!-- ✅ CORRECT -->
<div class="canvas-card">
  <div class="chrome-min">...</div>
  <div style="flex:1;padding:0;display:grid;grid-template-rows:auto 1fr auto;gap:3vh">Body</div>
</div>
```

**Self-Check Command**: `grep "padding:.*5vw" index.html` — if `padding:Xvh 5vw Yvh` matches inside direct children of `canvas-card`, it is an error (except `.half` / decorative layers).

---

### 0-B. Swiss Header Zone: Kicker Must Be ABOVE Display Headline (Never Side-by-Side)

**Symptom**: Subheadings (`.t-meta` / `.t-cat`) and display headlines are squeezed onto the same line, creating cluttered left/right blocks and destroying visual hierarchy.

**Root Cause**: `grid-template-columns:auto 1fr` forces two vertically stacked elements into side-by-side columns.

**Remedy**:
```html
<!-- ❌ WRONG -->
<div data-anim="head" style="display:grid;grid-template-columns:auto 1fr;gap:3vw;align-items:end">
  <div class="t-meta">METHODOLOGY · 03</div>
  <h2 class="h-xl-zh">Why N+1</h2>
</div>

<!-- ✅ CORRECT: Flex column vertical stack -->
<div data-anim="head" style="display:flex;flex-direction:column;gap:1.4vh">
  <div class="t-meta">METHODOLOGY · 03</div>
  <h2 class="h-xl-zh">Why N+1</h2>
</div>
```

---

### 0-B-2. Swiss Cover / Closing Defaults: Full-bleed IKB + ASCII Dynamic Field + White Weight 200 (Mandatory)

**Symptom**: Cover or closing uses light white background, lacks ASCII breathing fields, or features heavy bold titles.

**Remedy**:
- **Cover**: `<section class="slide accent">` full-bleed IKB + `<canvas class="ascii-bg">` + white weight 200 title. Emphasized terms use `font-style:italic;font-weight:300` (never accent color). Do not add large numbering "01" (already in `chrome-min`).
- **Closing**: `<section class="slide split">` + Left `.half.b-accent` + ASCII canvas / Right paper white with 3 takeaways (item 03 highlighted in `var(--accent)`).
- This creates an opening full-bleed IKB ↔ closing half-bleed IKB color loop.

---

### 0-C. Swiss Display Typography Dual Constraints: `min(Xvw, Yvh)` where Y ≥ X × 1.6

**Symptom**: Large typography appears tiny on standard 16:9 displays because Y constraint was set too aggressively (e.g. `min(7vw, 10vh)`), clipping height prematurely.

**Recommended Dual Constraints**:
- `h-hero`: `min(11.6vw, 19vh)`
- `h-xl`: `min(7vw, 12vh)` ~ `min(7.4vw, 13vh)`
- Large KPI numerals: `min(8.4vw, 14vh)`
- Medium numbers / step indices: `min(4.6vw, 8.5vh)` ~ `min(5.6vw, 10vh)`

---

### 0-D. Swiss Mixed Media: Sharp Corners, Uniform Heights, Evidence Only

**Symptom**: Images use rounded corners, dropshadows, consumer app card styling, or mismatched aspect ratios.

**Rules**:
- All images and frames must have sharp 90-degree corners (`border-radius:0`), zero dropshadows, and zero heavy borders.
- Images in multi-image grids (S15/S16) must share identical height tokens (`.h-22`, `.h-26`, or `.r-21x9`).
- Images serve as visual evidence, either as S22 hero visuals or placed in S15/S16 modular grids.
- Screenshot backgrounds must adapt to the active theme palette and support clean cropping (`21:9`, `16:10`, `4:3`, `1:1`) without containing ad-hoc headings or logos.
- Text over image / full-bleed visuals must verify quiet zones: at least 30% low-detail area to carry titles; do not blindly slap dark/white overlay scrims over whole slides.

**Self-Check Commands**:
- `grep -E "frame-img.*border-radius|box-shadow" index.html` — delete if found.
- `grep -n "data-image-slot" index.html` — ensure every local image has a slot declaration.

---

### 0-D-2. Swiss Bottom Pagination Safe Zone: Content Must Not Collide with Nav

**Symptom**: Image captions, footnotes, timeline labels, or bottom KPIs are obscured by bottom pagination dots or sit uncomfortably close.

**Root Cause**: `#nav` is fixed at `bottom:2vh`. Aligning main content to bottom without buffer causes visual collision.

**Remedy**:
- Maintain at least `3vh` breathing room between bottom-most content and pagination controls.
- When bottom alignment is needed, control image height first, then add `.nav-safe-bottom` or `.nav-safe-bottom-tight` to the container.
- Never write hardcoded `bottom:2vh` / `bottom:0` on narrative copy.

---

### 0-D-3. Measurement Verification: Measure Overflow and Negative Space Before Altering Layouts

**Symptom**: A slide overflows by only 20-30px, but refactoring deletes large sections, leaving excessive emptiness; or headings touch body copy without detection.

**Remedy**:
- Run `node <SKILL_ROOT>/scripts/validate-swiss-deck.mjs path/to/index.html`.
- When Playwright is available, the validator computes exact rendered dimensions:
  - `M1 DOM/visual overflow`: Measures exact overflow pixels and flags the culprit elements.
  - `M1 bottom whitespace`: Measures bottom negative space and active content height.
  - `M1 nav-safe`: Checks if lowest content breaches the pagination safe boundary.
  - `M2 title gap`: Measures clearance between titles and subsequent content blocks.

**Overflow Correction Tiers**:
- `1-40px` over: Micro-adjust only; nudge content upward or tighten one gap/padding by 20-40px; do not delete copy.
- `40-90px` over: Compact local gaps/padding or reduce one block height; prioritize retaining copy.
- `90-160px` over: Slightly reduce display title or compress one paragraph before considering slide splitting.
- `160px+` over: Switch to higher-capacity layout, merge blocks, or remove redundant copy.

---

### 0-E. Swiss Template Fidelity Guard: Original PPT Is Golden Source

**Symptom**: Generated slides resemble Swiss style superficially but drift in weight, spacing, timeline structures, and card density over iterations.

**Remedy**:
- `assets/template-swiss.html` is the golden source snapshot, validated against actual rendered slide usage.
- Display headlines use `font-weight:200`, with emphasized words/numbers in `300`; keep `.h-hero` / `.h-xl` lightweight (never restore 800/900).
- Isolate new image capabilities to S22/S15/S16 slots without inventing unregistered body structures.

---

### 0-F. Dual Visual + Code Verification: Never Inspect HTML Alone

- Open the reference PPT and the rendered HTML side by side.
- Wait 1-2 seconds for entrance animations to settle before evaluating layout.
- Check visual hierarchy: headline weight, header clearance, body density, image alignment, nav safe zones.
- Cross-reference code: verify correct layout selection, presence of required components, and absence of component abuse.

---

### 0. Mandatory CSS Class Validation Before Generation (Most Important)

**Symptom**: Pasting layout snippets into HTML results in completely broken styling—headlines revert to sans-serif fallbacks, stat cards lose typography, pipelines collapse into messy rows.

**Root Cause**: If `<style>` lacks class definitions, the browser falls back to raw default browser styles.

**Remedy**:
- **Always read the corresponding template `<style>` first**: Style A reads `assets/template.html`, Style B reads `assets/template-swiss.html`.
- Common missing classes: `h-hero / h-xl / h-sub / h-md / lead / meta-row / stat-card / stat-label / stat-nb / stat-unit / stat-note / pipeline-section / pipeline-label / pipeline / step / step-nb / step-title / step-desc / grid-2-7-5 / grid-2-6-6 / grid-2-8-4 / grid-3-3 / frame / img-cap / callout-src`.
- If a class is missing, add it to `<style>` in the template rather than writing fragile inline overrides everywhere.

---

### 1. Do Not Use Emojis as Icons

**Symptom**: Using emojis (🎯 💡 ✅) in editorial magazine or Swiss decks destroys elegance.

**Remedy**: Use the Lucide icon library via CDN:
```html
<script src="https://unpkg.com/lucide@latest/dist/umd/lucide.min.js"></script>
...
<i data-lucide="target" class="ico-md"></i>
...
<script>lucide.createIcons();</script>
```
Common icon names: `target / palette / search-check / compass / share-2 / crown / check-circle / x-circle / plus / arrow-right / grid-2x2 / network`.

---

### 2. Images Crop Only at Bottom (Never Clip Left, Right, or Top)

**Symptom**: Using `aspect-ratio` on images in constrained grids clips critical details like top window header bars or overflows parent containers.

**Remedy**: Use **fixed height + overflow hidden** on image containers, with `object-fit:cover + object-position:top`:
```html
<figure class="frame-img" style="height:26vh">
  <img src="screenshot.png">
</figure>
```
`.frame-img img` defaults to `object-position:top` in CSS to ensure only lower portions are cropped when necessary.

---

### 2b. Light Slides with Dark WebGL = Muddy Greys (Theme Desynchronization)

**Symptom**: White light slides paired with dark WebGL backgrounds look murky and muddy.

**Remedy**:
- `slide hero dark` pairs with dark WebGL background.
- `slide hero light` pairs with light WebGL background (`body.light-theme`).
- Standard `slide light` body slides use heavy opaque white overlays (`92-95%`) so text remains crisp.

---

### 2b-2. Entire Deck Is Uniform Light Without Narrative Rhythm

**Symptom**: 20 consecutive light slides feel monotonous and fatigue the audience.

**Remedy**:
- Follow a 1:2-3 rhythm between hero and body slides.
- Use hero dark for opening and major act breaks, hero light for key questions, and light for dense data/body content.

---

### 2c. Chrome Header and Kicker Must Not Repeat the Same Text

**Symptom**: `chrome` top bar and `kicker` subheading contain identical text.

**Remedy**:
- `chrome` displays global chapter metadata (e.g. `Act I · Core Principles · 02 / 24`).
- `kicker` displays the specific slide categorization or angle (e.g. `METHODOLOGY · 01`).

---

### 3. Display Headlines Must Not Overflow Screen Width / Wrap Awkwardly

- Ensure headlines do not wrap into single orphaned characters per line.
- Apply `letter-spacing:-.03em` ~ `-.05em` and `line-height:.9` ~ `.95` on large display titles.

---

### 4. Typographic Roles: Serif Headlines, Sans-Serif Body (Style A)

- **Style A (Digital Magazine)**: Display titles use serif typography (`--serif` / SongTi / Georgia), body text uses sans-serif (`--sans` / Inter / PingFang).
- **Style B (Swiss)**: Pure sans-serif system (`--sans` Inter / Helvetica Neue) + monospace numbers (`--mono` JetBrains Mono).

---

### 4b. Images Must Not Use `align-self:end` to Stick to Bottom

Images should align naturally with content baselines or top content axes, reserving bottom space for captions and pagination safe zones.

---

### 4c. Images Must Not Retain Uncontrolled Arbitrary Aspect Ratios

Standardize image aspect ratios to `21:9`, `16:10`, `16:9`, `4:3`, or `1:1` using `.frame-img` containers.

---

### 5. Never Add Heavy Borders or Drop Shadows to Images

Keep image frames flat, elegant, and borderless or hairline-bounded (`1px solid var(--border-subtle)`).

---

## 🟡 P1 · Layout & Typographic Rhythm

### 6. Alternate Between Hero and Body Slides

- 1 Cover (Hero Dark)
- 2-3 Body Slides (Light)
- 1 Act Break / Key Takeaway (Hero Light / Dark)
- Maintain visual interest across the presentation arc.

### 7. Alternate Between Big Statements and Dense Modular Slides

Pair high-impact single-sentence statement slides with structured multi-column data or card grids.

### 8. Maintain Consistent Terminology Across Languages

Keep terms like "Skills", "Harness", "Pipeline", and "Agent" unified in casing and terminology throughout all slides.

### 9. Page Numbering in `.chrome` Must Remain Consistent

Verify that static `XX / NN` numbering in `.chrome` aligns with total slide counts and navigation dot indexes.

### 9b. Animation System: Every Slide Must Have `data-anim` Tags

- Add `data-anim` to leaf elements: kicker, title, lead, callout, stat-card, figure.
- **Hero slides**: Add `data-anim` to all core blocks (kicker + title + lead + meta-row).
- **Special recipes**:
  - Quote → `data-animate="quote"` + `<span data-anim="line">` per line
  - Comparison → `data-animate="directional"` + `data-anim="left"` / `data-anim="right"`
  - Pipeline → `data-animate="pipeline"` + `data-anim="step"` per stage

### 9c. Pipeline Slides Must Include `data-animate="pipeline"`

Enables interactive step-by-step illumination using arrow keys/spacebar before transitioning to subsequent slides.

---

## 🟢 P2 · Visual Polish

### 10. WebGL Background Scrim Opacity

- **Dark hero**: Scrim 12-15% (WebGL prominently visible)
- **Light hero**: Scrim 16-20% (WebGL softly visible without compromising legibility)
- **Standard light/dark**: Scrim 92-95% (near-opaque, crisp text)

### 11. Light Hero Shader Must Avoid Strong Center Points

Use domain-warped subtle FBM flow rather than radial vortexes in light themes, maintaining paper/silver background tones.

### 12. Dark Hero Allows High-Contrast Dynamic Shaders

Holographic Dispersion and titanium caustics excel against black backdrops.

### 13. Bilateral Text & Image Alignment

- Left text column: `justify-content:space-between` (title at top, quote/callout anchored at base)
- Right image column: natural top alignment matching content baseline (add `margin-top:7vh` ~ `9vh` if matching body baseline rather than top display title)
- Grid container: `align-items:start`

### 13b. Title & Content Clearance

Maintain `margin-top:6vh` ~ `8vh` between display headlines and narrative/grid content below.

### 13c. UI Screenshots Must Avoid Distorted Ultra-Wide Stretching

Break expansive UI flows into 2-3 focused modular panels sharing a uniform height token (`.h-16`, `.h-18`, `.h-22`).

### 13d. Generated Media Must Not Pre-embed Slide Chrome

AI-generated imagery must contain only the raw visual subject—never pre-render titles, headers, slide numbers, or borders directly into the bitmap.

### 13e. Diverse Layout Selection in Swiss Decks

A 7-8 slide Swiss deck must leverage at least 6 distinct S-numbered layouts across heroes, timelines, cards, diagrams, and image slots.

### 13f. Chinese Display Headline Scaling

Scale two-line headlines down to `min(5.8vw,10.2vh)` or `min(5.2vw,9.2vh)` when character density demands greater restraint.

### 14. Subtle Border Radii (Style A vs Style B)

- **Style A**: Slight rounded corners permitted on cards/images (`4px` ~ `8px`).
- **Style B (Swiss)**: Strictly 90-degree square corners (`border-radius:0`).

---

## 🔵 P3 · Operational Details

### 15. Relative Asset Paths

Store assets under `images/` and reference via relative paths `images/xxx.png`.

### 16. Slide Numbering Fixed in `.chrome`

Maintain explicit static `XX / NN` numbering in `.chrome` headers matching total slide counts.

### 17. Preserve Navigation Handlers

Retain default keyboard (←/→/Space/Home/End), touch swipe, scroll wheel, and dot navigation listeners.

### 18. Use `min-height:80vh` Instead of Hardcoded `height:100vh`

Use `min-height:80vh + align-content:center` to prevent content clipping caused by browser chrome and toolbars.

---

## 🧪 Final QA Checklist

Verify every checkbox before shipping the deck:

```
Pre-Flight Checks (Before Generation)
  □ Read <style> in template.html / template-swiss.html, confirming all required classes exist
  □ Selected specific layouts for every slide (Layout 1-10 or S01-S22)
  □ Drafted Theme Cadence Table: explicitly assigned hero dark / hero light / light / dark
  □ Cadence Table satisfies rules: no 3 consecutive identical themes / ≥1 hero dark + ≥1 hero light (decks >8 slides)
  □ `<title>` updated to actual deck title (zero "[Required]" placeholders remaining)
  □ Swiss: Cover is `slide accent` full-bleed IKB + `<canvas class="ascii-bg">` (not white background)
  □ Swiss: Closing is `slide split` + Left `b-accent` + ASCII canvas / Right white 3 takeaways (item 03 in var(--accent))
  □ Swiss: `grep -c "ascii-bg" index.html` ≥ 2 (one cover + one closing)
  □ Swiss: Cover omits duplicate large number "01" (already in chrome)
  □ Swiss: Emphasized words on IKB background use `font-style:italic`, not `color:var(--accent)`

Content Quality
  □ Balanced slide distribution across acts
  □ Zero emoji icons (Lucide icon library used throughout)
  □ Consistent technical terminology (Skills, Harness, Agents, Pipelines)
  □ Clear 3-tier hierarchy per slide: Kicker + Headline + Body

Typography & Layout
  □ Zero awkward single-character line wraps on display titles
  □ Image grids use height:Nvh instead of aspect-ratio
  □ Images cropped strictly at bottom; top and sides intact
  □ Font pairings strictly adhere to active style system
  □ Distinct clearance between multi-group pipeline stages

Visual Polish
  □ Hero and body slides alternate in balanced rhythm
  □ WebGL background visible through hero scrims
  □ Sharp square corners throughout Swiss decks
  □ Zero heavy borders or muddy dropshadows

Interaction & Runtime
  □ Navigation functions smoothly (← → Space Swipe Dots)
  □ Navigation dots accurately match total slide count
  □ Chrome page numbers match actual slide indices
  □ ESC toggles overview grid (if enabled)
  □ 'B' key toggles low-power static mode (`B Static` / `B Dynamic`)

Animation System
  □ Local fallback `assets/motion.min.js` present
  □ Low-power mode halts RAF loops while keeping content fully visible
  □ Elements enter sequentially via staggered cascade
  □ Quote slides declare `data-animate="quote"` with `<span data-anim="line">`
  □ Comparison slides declare `data-animate="directional"` with left/right tags
  □ Pipeline slides declare `data-animate="pipeline"` with `data-anim="step"`
  □ `grep -c 'data-anim' index.html` ≥ Slide Count × 3
```
