# Top 100 Presentation Design Rules

Definitive, opinionated rules for world-class presentation design — drawn from Apple, McKinsey, BCG, Nielsen Norman Group, Gestalt psychology, and cognitive science research. Each rule is a law, not a suggestion.

> **Adapting to the fixed 1920×1080 stage:** Pixel/point values below assume a ~1280px-wide baseline slide (a common projector/deck reference size). Frontend Slides authors at 1920×1080. Scale linearly (×1.5) when a rule gives a concrete number — e.g. "72pt margin" → 108px at 1920 width, "20px body text" → 30px. When in doubt, prefer the concrete tokens already defined in `html-template.md` and `STYLE_PRESETS.md` (title/subtitle/body sizes, `--slide-padding`, `--content-gap`) — those are already calibrated to the 1920×1080 canvas. Use this file for the *principle*, not the literal pixel value, whenever the two disagree.

---

## TYPOGRAPHY (Rules 1–20)

**Rule 1: Maximum 2 typefaces per deck.**
One display font for titles and headings. One text font for body copy, captions, and labels. More than 2 fonts creates visual chaos. When in doubt, use one.

**Rule 2: Never use default system fonts.**
Arial, Calibri, Helvetica, Times New Roman, and Roboto communicate "default." They signal that no typographic decision was made. Every presentation deserves a deliberate font choice.

**Rule 3: Build the typographic scale using the Golden Ratio (1.618).**
If body text is 20px: section subtitle ≈ 32px (×1.618), slide title ≈ 52px (×1.618 again), hero display ≈ 84px. This mathematical ratio produces naturally harmonious hierarchy.

**Rule 4: Minimum body text size is 16px (20pt) for in-room presentations.**
Text smaller than 16px at slide dimensions cannot be read from the back row. Never sacrifice legibility for fitting more content. If the text doesn't fit, cut the content.

**Rule 5: Never justify body text on slides.**
Justified alignment creates uneven word spacing — rivers of white space between words — that interrupts reading flow and imposes extraneous cognitive load. Left-align all body text.

**Rule 6: Center-align only short display text, never body copy.**
Center alignment forces the eye to hunt for the start of each new line. Reserve it for single-line titles on hero slides, pull quotes, and short statistic labels.

**Rule 7: Title line height: 1.2–1.3×. Body line height: 1.5–1.8×.**
Compressed leading (line height) on headings creates a visual block that reads as a unit. Expanded leading on body text reduces crowding and improves readability at small sizes.

**Rule 8: Apply tight tracking to large display type (−0.02em to −0.05em).**
Large headline type at default tracking looks loose and airy. Tighten letter-spacing slightly to make large text read as a dense, unified block.

**Rule 9: All-caps only for short labels, eyebrows, and captions.**
All-caps body text dramatically reduces reading speed by eliminating the ascender/descender shape cues that make words recognizable. Never use all-caps for anything longer than 4 words.

**Rule 10: Use font weight (bold vs. regular) before color to create hierarchy.**
Weight-based hierarchy is more robust than color-based hierarchy — it works in greyscale, on projectors with washed-out color, and for colorblind viewers.

**Rule 11: Maintain one consistent heading size for all equivalent slides.**
If content slide titles are 40px, every content slide title is 40px. If section header titles are 52px, every section header is 52px. Inconsistent heading sizes destroy hierarchy coherence.

**Rule 12: Import fonts from Google Fonts with a CSS fallback stack.**
```css
font-family: 'Chosen Font', Georgia, serif;
```
Always specify at least one web-safe fallback. Font loading failure with no fallback breaks the entire design.

**Rule 13: Use optical sizing for display fonts when available.**
Many variable fonts include optical sizing (different glyph designs for display vs. text sizes). Use the display optical size for titles above 32px and text optical size for body copy below 24px.

**Rule 14: Avoid more than one weight variant per font in a single slide.**
Regular + Bold is sufficient. Regular + Bold + Light + Italic on a single slide creates weight competition that undermines hierarchy. One weight for titles, one for body, one for captions.

**Rule 15: Letter-space ALL-CAPS text by +0.05em to +0.15em.**
All-caps text at default tracking looks cramped. Adding letter-spacing compensates for the absence of natural inter-word visual rhythm.

**Rule 16: Orphans (single words on the final line of a paragraph) must be eliminated.**
A single word on the last line of a block of text creates visual imbalance. Rewrite the line, adjust line breaks, or use non-breaking spaces to prevent orphans.

**Rule 17: Never use more than one italic font in a single slide.**
Italic is a strong emphasis signal. When multiple elements are italicized, the emphasis cancels itself. Reserve italic for one type of content: quotes, or technical terms, or soft emphasis — not all three.

**Rule 18: Titles should never wrap to more than two lines.**
A title that wraps to three or more lines suggests the title is too long. Cut it. Action titles should be assertive and compact — one line is ideal, two lines acceptable, three is a rewrite.

**Rule 19: Numbers in titles should use tabular (monospaced) figures.**
Use `font-variant-numeric: tabular-nums` so numbers in data callouts, statistics, and inline figures align cleanly in tables and lists.

**Rule 20: Use em-dashes (—) not hyphens (-) for parenthetical statements.**
Hyphens in typeset text signal a missing em-dash or a failed character encoding. Em-dash is a professional typographic standard. Same for proper quotation marks (" ") over inch marks (" ").

---

## COLOR (Rules 21–40)

**Rule 21: Maximum 4–6 colors for the entire deck.**
Background, primary text, secondary text, one accent, one data highlight, and one border/divider. More than 6 colors in a single presentation signals visual indiscipline.

**Rule 22: One accent color per slide. On one element. The most important one.**
If three elements on a slide use the accent color, no single element is emphasized. The accent works by contrast against a field of neutral. Dilute it and it disappears.

**Rule 23: Body text must achieve minimum 4.5:1 contrast ratio against its background.**
WCAG AA standard. Not just for accessibility — low contrast imposes extraneous cognitive load on every viewer. Test with a contrast checker before finalizing.

**Rule 24: Large text (bold, 24px+) requires minimum 3:1 contrast ratio.**
Large text requires less contrast to be legible. However, exceeding 4.5:1 for all text is always the safer choice.

**Rule 25: Never use color as the sole differentiator for data series.**
Approximately 8% of males have color vision deficiency. Use both color AND shape, pattern, or direct labeling to differentiate data series. Color enhances; it never operates alone.

**Rule 26: Use color temperature deliberately and consistently.**
Cool colors (blue, indigo, teal): calm, analytical, trustworthy. Warm colors (orange, red, amber): energetic, urgent, attention-demanding. Use temperature to match the emotional register of the content, not randomly.

**Rule 27: Use 60-30-10 color distribution.**
60% dominant (background and large surfaces). 30% secondary (text, containers, secondary elements). 10% accent (calls-to-action, highlights, critical data points). Shift these ratios only for dramatic hero moments.

**Rule 28: Gradient usage: one gradient, one purpose.**
A subtle gradient on the background adds depth. A gradient on a card, another on an icon, another on a button creates chaos. One gradient per design, used consistently.

**Rule 29: Never use red and green as the only differentiators.**
Red-green color blindness (deuteranopia) is the most common form. If your chart differentiates categories using only red and green, approximately 8% of your male audience cannot interpret it.

**Rule 30: Dark backgrounds + white type for drama; light backgrounds + dark type for clarity.**
Dark-on-light reads better for text-heavy content. Light-on-dark is more dramatic for cinematic, data, or product presentations. Never reverse mid-deck without a clear design system reason.

**Rule 31: Use color to encode meaning, never decoration.**
If every bar in a chart is a different color, color carries no information. It's decorative noise. Use the same color for all bars in a comparison chart. Use color change only when it encodes a meaningful category difference.

**Rule 32: Black is not #000000.**
Pure black text on white background creates uncomfortable high contrast that fatigues the eye. Use near-black (#0a0a0f, #1a1a2e, #111827) for dark backgrounds and dark text (#1e293b, #0f172a) for light backgrounds.

**Rule 33: White is not #FFFFFF.**
Pure white on dark backgrounds creates glare and bloom, especially on projectors. Use near-white (#f8fafc, #f1f5f9) for text on dark backgrounds.

**Rule 34: Test every color choice on a projector before the final presentation.**
Projectors wash out saturation, shift hue, and reduce contrast relative to monitor previews. Colors that work on screen may fail in the room. Always test in the presentation environment.

**Rule 35: Transparency/opacity for background elements: maximum 15%.**
Background decorative elements (geometric shapes, watermark logos, texture overlays) should be nearly invisible — 8–15% opacity. More than 15% competes with the foreground content.

**Rule 36: Use tints (color + white) and shades (color + black), not random colors, for data series.**
For a series of 5 data bars in the same category, use 5 tints of the primary color (100%, 80%, 60%, 40%, 20% saturation). This creates visual coherence while maintaining differentiability.

**Rule 37: Avoid rainbow palettes in data visualization.**
Using a full spectrum of colors (red, orange, yellow, green, blue, purple) for data categories implies an ordering or progression that may not exist. Use categorical palettes designed for color blindness safety.

**Rule 38: Status colors must follow convention: red = warning/bad, green = good, amber = caution.**
Audiences have deeply ingrained status color associations. Using green for a negative result or red for a positive one requires additional cognitive effort to override the instinct.

**Rule 39: Text over photography always needs a scrim.**
Placing text directly on a photograph without a dark overlay, gradient, or blur creates legibility problems regardless of how "clean" the photo looks on screen. A 40–60% opacity dark scrim behind text is always required.

**Rule 40: Color names in CSS variables must be semantic, not descriptive.**
Use `--primary`, `--accent`, `--danger`, `--text-muted` — not `--blue`, `--orange`, `--light-gray`. Semantic names survive rebranding; descriptive names don't.

---

## LAYOUT & SPACING (Rules 41–60)

**Rule 41: All spacing is a multiple of 8.**
The 8-point grid (8, 16, 24, 32, 48, 64, 72px) creates mathematical consistency across all spacing decisions. This consistency is perceived as professionalism even when the audience can't articulate why.

**Rule 42: Minimum slide margin is 72pt (1 inch) on all sides.**
Content pushed to the slide edge looks cramped and is difficult to read. For widescreen (16:9) presentations, proportionally larger margins (80–96pt) improve the premium feel.

**Rule 43: Padding inside containers: minimum 16px, preferred 24px.**
Text that touches the edge of a containing box (card, callout, table cell) looks trapped. Generous padding signals deliberate design.

**Rule 44: Group related elements with proximity, not boxes.**
If elements belong together conceptually, placing them close together communicates the grouping without visual noise. Adding a box around them doubles the visual elements — often unnecessarily.

**Rule 45: Align everything to something.**
No element should be positioned arbitrarily. Every element aligns to the grid, to another element, or to a deliberate visual axis. Misaligned elements look like mistakes.

**Rule 46: Left-align text elements to the same left edge.**
When multiple text elements (title, body, source) share the same left alignment point, the slide reads as a coherent unit. Mixed alignment points create visual disorder.

**Rule 47: Apply the Rule of Thirds for compositional balance.**
Divide the slide into a 3×3 grid (9 equal sections). Place key elements along the grid lines or at the 4 intersection points ("power points"). This creates more dynamic and engaging compositions than dead-center placement.

**Rule 48: Symmetrical balance for conservative audiences; asymmetrical for dynamic ones.**
Symmetrical: elements mirrored across a central axis → formal, stable, traditional. Asymmetrical: different elements creating visual equilibrium → dynamic, modern, creative. Match to the audience and context.

**Rule 49: Between-section spacing must be larger than within-section spacing.**
The eye reads space as organizational structure. If the gap between an icon and its label is 8px and the gap between two different features is also 8px, they look like the same level of organization.

**Rule 50: Use whitespace asymmetrically on hero/full-bleed slides.**
A dramatic amount of whitespace on one side of a full-bleed slide (e.g., 70% of the slide is image, 30% is text on a dark overlay) creates tension and dynamism. Centering everything feels static.

**Rule 51: Slide margin gutters must be consistent across the entire deck.**
If the title starts 72px from the left edge on slide 1, it starts 72px from the left edge on slide 22. Inconsistent margin gutters make the deck look like it was assembled by multiple people without a system.

**Rule 52: Use the 4-point grid for micro-spacing.**
Within-element spacing (gap between icon and label, padding inside a button, space between a number and its unit) uses 4-point increments: 4, 8, 12, 16. The 8-point grid governs macro layout; 4-point governs detail.

**Rule 53: Image to text spatial contiguity: never more than 24px separation.**
Per the Split-Attention Effect from Mayer's multimedia learning principles, related images and text placed far apart impose extraneous cognitive load. Keep them adjacent.

**Rule 54: Header area + body area + footer area is the default structural grid.**
Every content slide occupies three zones: the title header (top ~20% of slide), the content body (middle ~65%), and the attribution/source footer (bottom ~15%). Maintain these zones across all content slides for consistency.

**Rule 55: Row grids over column grids for reading-primary content.**
For content that follows a reading sequence (bullet list, numbered steps, narrative), a header+body row grid preserves the vertical reading flow. Column grids work for comparative or parallel content.

**Rule 56: Column grids by content type:**
- 2-column: Text + image, comparison (problem vs. solution), two data series
- 3-column: Process steps, product features, team grid (3 people)
- 4-column: Metrics dashboard, quarterly comparisons, 4-step process
- 6-column: Data-dense layouts with multiple sub-columns

**Rule 57: Never crowd a full-bleed image with heavy text.**
A full-bleed image loses impact when 60% of it is covered by text boxes. Use full-bleed images for minimal text moments — a single quote, a single stat, a single title.

**Rule 58: Use an 8-column layout grid for complex multi-element slides.**
Divide the slide into 8 invisible columns (each ~155px wide at 1280px). All elements snap to column boundaries: a full-width element spans all 8, a half-width spans 4, a third-width spans 2.67 (round to 3).

**Rule 59: Maintain a visual center of gravity.**
Every slide should have one primary visual anchor — the element with the most visual weight. Without a center of gravity, the eye bounces without direction. With one, the eye enters there and radiates outward.

**Rule 60: Use generous whitespace for premium positioning.**
The more whitespace around content, the more valuable the content appears. Apple's product pages isolate key products in vast whitespace — the isolation signals premium quality. The same principle applies to slides.

---

## DATA VISUALIZATION (Rules 61–75)

**Rule 61: The chart title states the insight, not the chart type.**
"Revenue by Quarter" is metadata. "Q4 revenue sets a new single-quarter record" is an insight. The title should make the chart self-explanatory without additional explanation.

**Rule 62: Choose chart type using the Cleveland-McGill perceptual accuracy hierarchy.**
1. Position along common scale (bar charts) → 2. Position along non-aligned scales → 3. Length → 4. Angle (pie) → 5. Area (bubbles) → 6. Volume (avoid) → 7. Color hue (never as primary encoding)

**Rule 63: Bar charts for comparisons. Always.**
For any task that asks "which is larger," a bar chart is more accurately read than a pie chart, donut chart, or bubble chart. Default to bars.

**Rule 64: Horizontal bar charts when category labels are long.**
Long category names read better horizontally. A vertical bar chart with 30-character category labels forces diagonal or stacked text that is difficult to read.

**Rule 65: Line charts for trends over time. Always.**
The slope of a line encodes the rate of change more effectively than any other visual form. Never use a bar chart when showing a continuous time series.

**Rule 66: Never use 3D chart effects.**
3D effects add volume (the least accurate visual encoding) while obscuring the actual data. They exist to impress; they achieve the opposite with informed viewers.

**Rule 67: Label data series directly; avoid legends when possible.**
Legends require the viewer to look back and forth between the legend and the data, splitting attention (the Split-Attention Effect). Place labels directly on the series endpoints or inline.

**Rule 68: Annotate the key insight directly on the chart.**
Use a callout arrow, a highlight band, or a text label to point to the exact data feature being discussed. "Revenue inflection point — new pricing introduced" overlaid on the relevant point eliminates ambiguity.

**Rule 69: Remove all unnecessary chart ink.**
Per Tufte's data-ink ratio principle: maximize the proportion of ink that carries information. Remove chart borders, background fills, unnecessary gridlines, 3D shadows, and redundant tick marks. The data should be the only thing to look at.

**Rule 70: Maximum 5 gridlines per axis.**
More than 5 horizontal reference lines creates visual noise without improving precision. For most charts, 3 gridlines (representing 25%, 50%, 75% of the max value, or 3 clean year-markers) are sufficient.

**Rule 71: Start bar chart axes at zero.**
A bar chart whose Y-axis starts at a non-zero value visually misrepresents the relative magnitude of the bars. Starting at zero is a non-negotiable honesty standard.

**Rule 72: Exception to Rule 71: Line charts may start at a non-zero value.**
For line charts showing trends, the shape of the trend is more important than the absolute magnitude. A non-zero baseline can make subtle trends visible. Always label the minimum value clearly.

**Rule 73: Consistent color between chart elements and their labels.**
If the "Revenue" series uses the primary blue, the "Revenue" label uses the same blue. Color-label correspondence eliminates the need for a legend entirely.

**Rule 74: Show sample size (n=) on every statistical chart.**
A chart showing 94% satisfaction without showing that it's based on 12 responses is misleading. Sample size attribution is an honesty and credibility requirement.

**Rule 75: Use small multiples for comparing multiple data series.**
Rather than a cluttered chart with 6 overlapping lines, use 6 small identical charts (small multiples) arranged in a grid. The consistent scale across all 6 allows direct visual comparison.

---

## ANIMATION & INTERACTION (Rules 76–85)

**Rule 76: Every animation must carry semantic meaning.**
Animation that serves no informational purpose imposes extraneous cognitive load and impairs recall. Build, reveal, and path animations are acceptable. Spin, bounce, and fly-in are not.

**Rule 77: Slide transition duration: 300–400ms.**
Faster than 200ms and transitions feel abrupt. Slower than 500ms and the audience watches the animation instead of thinking about the content. The sweet spot is 300–400ms.

**Rule 78: Use easing (ease-in-out or ease-out), never linear.**
Linear animation (constant speed throughout) feels mechanical and unnatural. Ease-out (starts fast, ends slow) feels most natural for slide transitions. The physics of natural motion uses easing.

**Rule 79: Stagger reveal animations at 100–150ms offsets.**
When multiple elements enter a slide together, stagger their appearance by 100–150ms. This creates a cascade that guides the eye through the hierarchy rather than overwhelming with simultaneous motion.

**Rule 80: Never animate elements that are already visible.**
An element that is already on screen should not move unless the movement carries information (e.g., a progress bar growing, a data point being annotated). Moving stationary content for style creates distraction.

**Rule 81: Animation on content builds: fade-in + slight upward drift (translateY: 10–15px).**
This is the most natural and least distracting content reveal animation. The upward drift creates a sense of emergence; the fade prevents the harsh pop of instant appearance.

**Rule 82: Use pre-attentive motion for the single most critical element.**
The visual system detects motion before conscious attention engages. If one element needs to stand out above all others, a subtle pulse or attention-animation (2–3 cycles, then stop) can direct focus without being disruptive.

**Rule 83: Loop animations: maximum 3 cycles, then stop.**
Continuously looping animations are distracting. If an animation loop is necessary (to show a cyclical process, for example), it should stop after 3 cycles and require user interaction to replay.

**Rule 84: Disable animations for print/PDF export.**
Animations embedded in exported PDFs either don't work or render in unexpected ways. Ensure the presentation has a print-mode CSS that removes transitions and shows all elements in their final state.

**Rule 85: Touch and swipe support is mandatory for HTML presentations.**
Any HTML presentation should include touch event listeners for swipe-left/right navigation. A significant portion of reviews happen on tablets or phones.

---

## COGNITIVE & STRUCTURAL DESIGN (Rules 86–100)

**Rule 86: The 5-second test: a viewer should understand the main point within 5 seconds.**
Cover the slide title. Can you determine the main point in 5 seconds? If not, the visual hierarchy is broken. The most important element must be unmissable at a glance.

**Rule 87: Every slide must pass the "so what?" test.**
Ask "so what?" of every piece of content on every slide. If there is no clear answer, the content is not earning its place.

**Rule 88: Use only one level of bullet hierarchy.**
Sub-bullets (nested bullets) signal that the parent bullet is not self-contained — that additional explanation is needed. If a bullet needs a sub-bullet, either rewrite the parent or give the sub-bullet its own slide.

**Rule 89: The slide counter must always be visible.**
The audience always wants to know where they are in the presentation. A visible, consistent slide counter (e.g., "7 / 18" in a corner) reduces anxiety and allows the audience to calibrate their attention investment.

**Rule 90: Use the "does this serve the Big Idea?" filter on every design element.**
Not just content — every design element. A decorative geometric shape that doesn't serve the argument is visual noise. A color choice that doesn't reinforce meaning is arbitrary. Apply the filter to everything.

**Rule 91: Section headers must appear in the slide counter sequence.**
Section headers should be numbered in the overall slide count, not hidden. Hiding them from the count creates confusion about total slide count and creates misleading progress indicators.

**Rule 92: The appendix begins with an index slide.**
The first appendix slide should be an index of all appendix topics with their slide numbers. This makes the appendix navigable during Q&A.

**Rule 93: Logo usage: once on the title slide; once on the closing slide. Nowhere else.**
Repeating the company logo on every slide is a template habit that adds visual clutter without communicating anything additional. Audiences know whose presentation they're watching after the first slide.

**Rule 94: Source attribution: same size, same position, across all data slides.**
Source text should be 11–12px, using `var(--text-3)` (lowest-hierarchy text color), bottom-left or bottom-right of the slide, consistent position across all data slides.

**Rule 95: Use CSS custom properties (variables) for every design token.**
Colors, fonts, spacing values, and radii should all be defined as CSS custom properties in the `:root` block. This allows the entire deck to be rebranded by editing a single block of code.

**Rule 96: Structure body content zones as fixed-height areas.**
Title zone: top 18–22% of the slide. Content zone: 22%–85%. Footer/attribution zone: 85%–100%. Maintaining these fixed zones creates scroll-free reading and consistent visual rhythm.

**Rule 97: Every interactive element must have a visible hover state.**
Navigation buttons, clickable slide numbers, and any interactive element must show a clear visual change on hover: background color shift, border appearance, or color change. Invisible interactive elements create confusion.

**Rule 98: Apply semantic HTML to every slide element.**
`<h2>` for slide titles, `<h3>` for subheadings, `<p>` for body copy, `<blockquote>` for quotes, `<ul>` / `<ol>` for lists. Semantic HTML improves accessibility and makes the structure of the slide legible to screen readers.

**Rule 99: Export and review in the target format before declaring done.**
A presentation designed in one environment (1440px Retina display, dark mode) looks different in the target environment (1280px projector, no Retina). Always review in the exact final-delivery format.

**Rule 100: The first and last slides receive 10× the design attention of any other slide.**
The first slide forms the lasting first impression — it determines whether the audience gives the presenter credibility. The last slide is what the audience takes away and photographs. Polish these to perfection above all others.
