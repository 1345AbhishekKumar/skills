# Content Layout Reference

A library of content-slide layouts, adapted from cognitive-science-backed presentation design for Frontend Slides' fixed 1920×1080 stage model.

> **Scope note:** This file covers *content layout patterns* only — what goes inside a `.slide`. Navigation, stage scaling, keyboard/touch handling, and the progress indicator are already owned by `viewport-base.css` and the `SlidePresentation` controller in `html-template.md`. Do not duplicate a second nav/scaling system from here. Author every measurement below at fixed 1920×1080 coordinates (px), never `clamp()`/`vw` inside the stage — that belongs only to non-slide chrome outside the stage, per the Fixed Stage Rules in SKILL.md.

---

## Decision Matrix

Select layout type based on what the slide needs to communicate, not visual variety for its own sake.

| What the slide needs to do | Slide Type |
|---|---|
| Open the presentation | Title Slide |
| Transition between major sections | Section Header |
| Make a single argument with 2–4 support points | Content Slide |
| Present a single overriding metric | Big Stat / Number |
| Communicate a data insight visually | Data / Chart Slide |
| Show two options or timeframes side-by-side | Two-Column Comparison |
| Create emotional impact through a quote | Quote / Callout |
| Show sequence or evolution over time | Timeline / Process |
| Show how a system or workflow works | System / Architecture Diagram |
| Build credibility through people | Team Slide |
| Tell a client success story | Case Study |
| Show a customer's transformation journey | Customer Journey |
| Close and drive a specific action | CTA / Thank You |

---

## Design Principles Embedded in Every Layout (1920×1080 stage)

### Spacing system — 8-point grid, scaled to the 1920 canvas

```
12px  — micro gaps (icon-to-label, tight padding)
24px  — small gaps (between list items, internal padding)
36px  — medium gaps (between subsections)
48px  — large gaps (between major content blocks, section spacing)
72px  — section breathing room
96px  — major divisions, above/below key visuals
108px+ — margin / edge of slide (matches --slide-padding: 72px default; push to 96–108px for premium/editorial styles)
```

For fine-grain control, use 6-point increments: 6, 12, 18, 24, 30, 36...

These map directly onto the CSS custom properties already defined in `html-template.md` (`--slide-padding`, `--content-gap`) — extend that token set rather than hardcoding raw pixels per slide.

### Golden Ratio typography scale (fixed px at 1920 width)

Apply 1.618:1 ratio to build typographic hierarchy — this is the same math behind `--title-size` / `--subtitle-size` / `--body-size` in `html-template.md`:

```
Caption / Source:  18–21px
Body text:         24–30px
Section subtitle:  ~36–48px  (body × 1.618)
Slide title:       ~60–78px  (subtitle × 1.618)
Hero / Display:    96–144px+ (title × 1.618 for dramatic moments — title slides, Big Stat)
```

### Alignment rules
- **Body text:** Always left-aligned (most readable; follows natural Western reading path)
- **Slide titles:** Left-aligned (standard) or centered on title/hero slides only
- **Right-aligned:** Rare — decorative pull numbers or asymmetric labels
- **Justified:** Never — creates uneven word spacing (rivers of white) that increases reading friction

### Word count rule

**Under 30 words per content slide.** Less is always better. If content can't fit in 30 words, split the slide or move detail into a continuation slide (align with the density-mode rules in SKILL.md). Bullets: 0–4 maximum; prefer 0–2.

---

## 1. Title Slide

**Purpose:** Establish tone, topic, and credibility before the first word is spoken.
**Content:** Title, subtitle (optional), presenter, date/context.
**Design:** Full-bleed, dramatic, minimal text. The visual does the heavy lifting — this is the deck's first impression and sets the credibility bar for everything that follows.

```html
<section class="slide slide-title active">
  <div class="slide-bg-layer"></div>
  <div class="title-content">
    <div class="title-eyebrow reveal">COMPANY NAME · DATE</div>
    <h1 class="title-main reveal">The Presentation Title in Strong, Clear Language</h1>
    <p class="title-sub reveal">One-line subtitle or framing sentence</p>
    <div class="title-meta reveal">
      <span class="presenter-name">Presenter Name</span>
      <span class="separator">—</span>
      <span class="presenter-role">Title, Company</span>
    </div>
  </div>
</section>
```

**Sizing:** `.title-main` at `var(--title-size)` (fixed px, not clamp — e.g. 96–144px), `font-weight: 700–900`. Maximum 8 words in the title.

---

## 2. Section Header Slide

**Purpose:** Signal a major transition between acts. Give the audience a moment to reset.
**Content:** Section number + section name + optional one-line preview.
**Design:** Clean, bold, simple. Different enough from content slides to register as a transition — a chapter break.

```html
<section class="slide slide-section-header">
  <div class="section-number reveal">02</div>
  <div class="section-rule reveal"></div>
  <h2 class="section-title reveal">Section Name</h2>
  <p class="section-preview reveal">What this section will establish or prove</p>
</section>
```

**Sizing:** `.section-number` enormous (180–300px, `opacity: 0.15–0.3`, decorative anchor). `.section-title` at 60–84px.

---

## 3. Content Slide (Standard)

**Purpose:** Make a single argument with 2–4 supporting evidence points.
**Content:** Action title + bullet points or numbered list.
**Design:** Clear hierarchy. Bullets are complete thoughts, not fragments. Under 30 words total.

```html
<section class="slide slide-content">
  <header class="slide-header">
    <h2 class="slide-title reveal">Action title: verb + specific outcome</h2>
  </header>
  <div class="slide-body">
    <ul class="key-points">
      <li class="key-point reveal">
        <span class="point-number">01</span>
        <p class="point-text">First supporting evidence point — specific and quantified</p>
      </li>
      <li class="key-point reveal">
        <span class="point-number">02</span>
        <p class="point-text">Second supporting point — distinct from the first (MECE)</p>
      </li>
      <li class="key-point reveal">
        <span class="point-number">03</span>
        <p class="point-text">Third supporting point — completes the argument</p>
      </li>
    </ul>
  </div>
</section>
```

---

## 4. Content + Visual Split

**Purpose:** Pair a key argument with a supporting image, diagram, icon, or chart fragment.
**Content:** Action title + brief text (left) + visual (right).
**Design:** 45/55 or 40/60 split. The visual must directly illustrate the text — not decorate it. Keep related text and visual within 36px of each other (spatial contiguity / dual coding).

```html
<section class="slide slide-content-visual">
  <header class="slide-header">
    <h2 class="slide-title reveal">Action title describing the combined insight</h2>
  </header>
  <div class="slide-body split-layout">
    <div class="text-column reveal">
      <ul class="key-points compact">
        <li>Key point one — specific and brief</li>
        <li>Key point two — specific and brief</li>
        <li>Key point three — specific and brief</li>
      </ul>
    </div>
    <div class="visual-column reveal">
      <!-- Inline SVG diagram, chart, or illustration — must directly illustrate the text -->
    </div>
  </div>
</section>
```

---

## 5. Big Stat / Number Slide

**Purpose:** Make a single metric impossible to ignore. Create a visceral impression.
**Content:** One large number + context label + one-sentence explanation.
**Design:** The number IS the slide. Enormous. Centered. Everything else is a caption.

```html
<section class="slide slide-stat">
  <div class="stat-container">
    <div class="stat-eyebrow reveal">TOTAL ADDRESSABLE MARKET</div>
    <div class="stat-number reveal">$47B</div>
    <div class="stat-label reveal">Global enterprise workflow automation by 2027</div>
    <p class="stat-context reveal">Growing at 23% CAGR — 3× the rate of the broader SaaS market</p>
  </div>
</section>
```

**Sizing:** `.stat-number { font-size: 160px–280px; font-weight: 800; letter-spacing: -0.03em; color: var(--accent); line-height: 1; }` — fixed px at the 1920 stage, scaled with the deck's overall type ratio, never `clamp()`.

---

## 6. Data / Chart Slide

**Purpose:** Communicate a quantitative insight that words alone cannot convey.
**Content:** Action title stating the insight (not the topic) + chart/graph.
**Design:** The chart is the hero. Minimal surrounding text. Source attribution at bottom (18–21px, `var(--text-secondary)`, consistent position across all data slides).

**Chart type selection (Cleveland–McGill perceptual accuracy hierarchy — use higher-ranked forms for key comparisons):**
- Comparison across categories → **Horizontal bar chart** (position along common scale = most accurate)
- Trend over time → **Line chart**
- Part-to-whole (≤5 segments only) → **Bar chart**, preferred over pie chart
- Distribution → **Dot plot** or histogram
- Relationship/correlation → **Scatter plot**
- Flow through stages → **Funnel** or Sankey
- Never use → 3D charts, exploding pie charts, dual-axis bar+line combinations

```html
<section class="slide slide-data">
  <header class="slide-header">
    <h2 class="slide-title reveal">Customer acquisition cost fell 47% while LTV grew 2.3× over 18 months</h2>
  </header>
  <div class="chart-container reveal">
    <!-- Inline SVG for all charts — scalable, no external dependencies, authored at fixed viewBox -->
    <svg viewBox="0 0 1200 560" class="chart-svg" aria-label="Bar chart showing CAC and LTV trends">
      <!-- axes, gridlines (max 5 per axis), bars/lines using var(--accent) and a secondary token -->
    </svg>
    <div class="chart-legend">
      <span class="legend-item"><span class="legend-swatch"></span>Customer Acquisition Cost (CAC)</span>
      <span class="legend-item"><span class="legend-swatch"></span>Lifetime Value (LTV)</span>
    </div>
  </div>
  <p class="slide-source">Source: Internal analytics, Q1 2022–Q3 2023</p>
</section>
```

---

## 7. Two-Column Comparison

**Purpose:** Compare two options, show before/after, or contrast problem vs. solution.
**Content:** Two columns with visual differentiation (color, border, icon treatment).
**Design:** Columns must look visually different — not just layout twins. The contrast signals the evaluative difference.

```html
<section class="slide slide-comparison">
  <header class="slide-header">
    <h2 class="slide-title reveal">Our approach eliminates the tradeoff between speed and accuracy</h2>
  </header>
  <div class="comparison-grid">
    <div class="comparison-col col-problem reveal">
      <div class="col-header">
        <div class="col-icon col-icon-negative">⚠</div>
        <h3 class="col-title">Current Approach</h3>
      </div>
      <ul class="col-points">
        <li>Manual review takes 3–5 business days</li>
        <li>Error rate of 12% requires costly re-work</li>
        <li>No audit trail for compliance teams</li>
      </ul>
    </div>
    <div class="comparison-divider">→</div>
    <div class="comparison-col col-solution reveal">
      <div class="col-header">
        <div class="col-icon col-icon-positive">✓</div>
        <h3 class="col-title">With Our Platform</h3>
      </div>
      <ul class="col-points col-points-positive">
        <li>AI-assisted review completes in under 2 hours</li>
        <li>Error rate below 0.3% with confidence scoring</li>
        <li>Full audit trail auto-generated for every decision</li>
      </ul>
    </div>
  </div>
</section>
```

---

## 8. Quote / Callout Slide

**Purpose:** Create emotional impact through a powerful testimonial, insight, or data statement.
**Content:** The quote. The attribution. Nothing else — a single-channel focus moment.
**Design:** Massive text. The quotation mark is a visual element. High contrast. No competing elements.

```html
<section class="slide slide-quote">
  <div class="quote-wrapper">
    <div class="quote-mark">"</div>
    <blockquote class="quote-text reveal">
      This is the single most impactful operational tool we have deployed in the past decade.
    </blockquote>
    <div class="quote-attribution reveal">
      <span class="attribution-name">Sarah Chen</span>
      <span class="attribution-separator">·</span>
      <span class="attribution-role">CTO, Meridian Financial Group</span>
    </div>
  </div>
</section>
```

**Sizing:** `.quote-text { font-size: 42–64px; font-weight: 500; line-height: 1.4; font-style: italic; }` `.quote-mark { font-size: 280px; line-height: 0.8; opacity: 0.3; }` — fixed px, no `clamp()`.

---

## 9. Timeline / Process Slide

**Purpose:** Show sequence, phases, or evolution.
**Content:** 3–6 steps, each with label, brief description, and optional time marker.
**Design:** Horizontal preferred for up to 5 steps. Vertical for 6+.

```html
<section class="slide slide-timeline">
  <header class="slide-header">
    <h2 class="slide-title reveal">We reach profitability by Month 18 through three accelerating phases</h2>
  </header>
  <div class="timeline-track">
    <div class="timeline-item reveal" data-active="true">
      <div class="timeline-marker"><span class="marker-number">01</span></div>
      <div class="timeline-connector"></div>
      <div class="timeline-content">
        <h4 class="phase-title">Foundation</h4>
        <p class="phase-period">Months 1–6</p>
        <p class="phase-desc">Build core infrastructure, onboard 10 design partners</p>
      </div>
    </div>
    <div class="timeline-item reveal">
      <div class="timeline-marker"><span class="marker-number">02</span></div>
      <div class="timeline-connector"></div>
      <div class="timeline-content">
        <h4 class="phase-title">Traction</h4>
        <p class="phase-period">Months 7–12</p>
        <p class="phase-desc">Scale to 50 customers, launch second product line</p>
      </div>
    </div>
    <div class="timeline-item reveal">
      <div class="timeline-marker timeline-marker-highlight"><span class="marker-number">03</span></div>
      <div class="timeline-content">
        <h4 class="phase-title">Profitability</h4>
        <p class="phase-period">Months 13–18</p>
        <p class="phase-desc">Enterprise tier launches, cross-sell drives NRR above 130%</p>
      </div>
    </div>
  </div>
</section>
```

---

## 10. Team Slide

**Purpose:** Establish credibility through the people making it happen.
**Content:** 2–4 team members with name, role, and 1–2 credibility signals each.
**Design:** Grid layout. Equal visual weight per person. Use initials as avatar placeholders (no stock photos).

```html
<section class="slide slide-team">
  <header class="slide-header">
    <h2 class="slide-title reveal">Our team has built, scaled, and exited companies in this exact space</h2>
  </header>
  <div class="team-grid">
    <div class="team-member reveal">
      <div class="member-avatar">AB</div>
      <h4 class="member-name">Alex Brown</h4>
      <p class="member-role">CEO & Co-Founder</p>
      <ul class="member-credentials">
        <li>Former VP Product, Stripe</li>
        <li>Founded DataFlow (acq. $180M, 2021)</li>
      </ul>
    </div>
    <!-- Additional members in same pattern -->
  </div>
</section>
```

---

## 11. Case Study Slide

**Purpose:** Show real-world validation through a client's transformation story.
**Content:** 5-beat narrative arc (Context → Challenge → Approach → Results → Lesson).
**Design:** Results are the hero — make the numbers unmissable.

```html
<section class="slide slide-case-study">
  <header class="slide-header">
    <h2 class="slide-title reveal">Meridian cut compliance review time by 73% in 90 days</h2>
  </header>
  <div class="case-study-grid">
    <div class="case-beat reveal"><div class="beat-label">Context</div><p class="beat-text">$4B regional bank, 200-person compliance team, facing new SEC reporting requirements</p></div>
    <div class="case-beat reveal"><div class="beat-label">Challenge</div><p class="beat-text">Manual review process taking 3–5 days per filing; error rate of 12%</p></div>
    <div class="case-beat reveal"><div class="beat-label">Approach</div><p class="beat-text">Deployed AI-assisted review with confidence scoring and audit trail generation</p></div>
    <div class="case-beat case-beat-result reveal">
      <div class="beat-label">Results</div>
      <div class="result-stats">
        <div class="result-stat"><span class="result-number">73%</span><span class="result-label">Faster review</span></div>
        <div class="result-stat"><span class="result-number">0.3%</span><span class="result-label">Error rate</span></div>
        <div class="result-stat"><span class="result-number">$2.4M</span><span class="result-label">Annual savings</span></div>
      </div>
    </div>
    <div class="case-beat reveal"><div class="beat-label">Lesson</div><p class="beat-text">AI doesn't replace compliance experts — it eliminates the manual burden so they focus on judgment calls</p></div>
  </div>
</section>
```

---

## 12. Customer Journey Slide

**Purpose:** Show the audience what transformation looks like from the customer's perspective.
**Content:** Before → Discovery → Experience → After arc.
**Design:** Four stages with emotional progression. Include a customer quote in the After stage if available.

```html
<section class="slide slide-customer-journey">
  <header class="slide-header">
    <h2 class="slide-title reveal">Our customers move from frustrated to confident in under 30 days</h2>
  </header>
  <div class="journey-track">
    <div class="journey-stage stage-before reveal"><div class="stage-icon">😤</div><h4 class="stage-label">Before</h4><p class="stage-desc">Spending 3 days per month on manual reconciliation; missing errors; dreading audit season</p></div>
    <div class="journey-arrow">→</div>
    <div class="journey-stage stage-discovery reveal"><div class="stage-icon">💡</div><h4 class="stage-label">Discovery</h4><p class="stage-desc">Found through a CFO peer recommendation; 15-minute demo showed immediate ROI</p></div>
    <div class="journey-arrow">→</div>
    <div class="journey-stage stage-experience reveal"><div class="stage-icon">⚡</div><h4 class="stage-label">Experience</h4><p class="stage-desc">Setup in 2 hours; first automated reconciliation run on day one; team onboarded in a week</p></div>
    <div class="journey-arrow">→</div>
    <div class="journey-stage stage-after reveal"><div class="stage-icon">✨</div><h4 class="stage-label">After</h4><p class="stage-desc">Reconciliation now takes 20 minutes. Team repurposed to strategic analysis. Zero audit findings.</p></div>
  </div>
</section>
```

---

## 13. CTA / Thank You Slide

**Purpose:** Close with impact. Drive a specific, unambiguous action.
**Content:** Clear ask + contact/next step + optional closing visual.
**Design:** Should feel like a landing page conversion moment — intentional, not an afterthought. Per Rule 100 (design-rules.md), the first and last slides get 10× the design attention of any other slide.

```html
<section class="slide slide-cta">
  <div class="cta-content">
    <h2 class="cta-headline reveal">Ready to cut compliance review time by 70%?</h2>
    <p class="cta-sub reveal">Join 340 finance teams already using the platform</p>
    <div class="cta-primary-action reveal"><span class="cta-button-label">Schedule a 15-Minute Demo</span></div>
    <div class="cta-contact-info reveal">
      <span class="contact-item">hello@company.com</span>
      <span class="contact-separator">·</span>
      <span class="contact-item">company.com/demo</span>
    </div>
  </div>
  <div class="cta-bg-element"></div>
</section>
```
