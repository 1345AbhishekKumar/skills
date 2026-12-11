---
name: svg-forensic-analyzer
description: Use when user provides an SVG image file for forensic analysis, wants SVG security audit of an uploaded .svg image, dissect SVG image structure, inspect SVG image for malicious code or tracking. Primary input is an SVG image file, not code. Triggers on SVG image forensic, analyze this SVG image, SVG image dissection, SVG image threat scan.
---

# SVG Forensic Analyzer

A predictable lab for SVG. Every run follows the same process, producing a complete forensic report.

## Leading Words
These tokens anchor behavior. Use them in thought and in output.

- **dissect** — break the SVG into its inventory and tree
- **surface** — expose the attack surface, every script-capable vector
- **deobfuscate** — reveal concealment and encoding
- **provenance** — trace origin and metadata
- **render** — assess complexity and render risk
- **verdict** — synthesize to a single severity and recommendation

## Steps

### Step 1 — Acquire and normalize — handles SVG as image
Load SVG source from every input branch. SVG image is the primary branch.

**Branches:**
- **A — SVG image file** (`.svg` uploaded as image): This is your main path. Read the file from `/mnt/data/` as UTF-8 text, not as pixels. The platform may render it as an image, but the underlying file is XML. Use `file.read` or python `open(path, 'r', encoding='utf-8')` to get raw XML. Preserve line numbers.
- **B — Inline SVG code**: code block or pasted XML.
- **C — Raster screenshot of SVG** (`.png`, `.jpg` showing an SVG): Cannot reconstruct vector from pixels. Run `visual_grounding` to describe visible shapes, then ask user for raw `.svg` file for full forensic. Produce limited visual-only report and mark XML-dependent checks as `NEEDS_RAW`.

For all branches:
- Read raw bytes, preserve line numbers for Branch A/B
- Validate well-formed XML, detect encoding
- If file fails XML parse but extension is `.svg`, try tolerant read (strip BOM, try `utf-8-sig`, `latin-1`)
- Normalize entities for secondary parsing but keep raw view for line attribution

**Completion criterion:** For every input, branch identified (A/B/C), raw source acquired or visual fallback created, byte size recorded, XML well-formedness judged (or marked NEEDS_RAW for raster), and both raw and normalized DOM available for A/B. No input left unaccounted.

### Step 2 — Dissect structure
Build a full structural inventory.

- Root: `svg` attributes — `viewBox`, `width`, `height`, `xmlns`
- Tree: depth, total nodes, counts per tag (`path`, `g`, `defs`, `use`, `symbol`, `clipPath`, `filter`, `mask`, `pattern`, `foreignObject`, `image`, `text`, `animate*`)
- References: resolve `use href`, `xlink:href`, `url(#)`, build reference graph, flag orphaned defs and circular refs
- Namespaces: list all declared namespaces

**Completion criterion:** Inventory table complete with counts for every element type present, max depth measured, viewBox extracted, and reference graph with every `use` resolved to its target id. See `REFERENCE.md#dissection` for element list.

### Step 3 — Surface threat scan
Expose every script-capable and exfiltration vector. Check exhaustively.

Check `REFERENCE.md#threat-surface` for full pattern set:

- Active code: `<script>`, event handlers (`onload`, `onclick`, `onerror`, etc.), `javascript:` URIs, `<foreignObject>` with HTML/JS, `<iframe>`
- Externalization: `href`/`xlink:href` to http/https, `<image>` remote src, `@import`, external fonts
- Animate abuse: `animate` setting `href`, `attributeName` with URL
- Data URI: `data:text/html`, `data:application/javascript`, `data:image/svg+xml` nested
- Entity expansion: internal DTD entities, billion laughs pattern

For each hit record: line number, snippet, element path, risk level.

**Completion criterion:** Every pattern in `REFERENCE.md#threat-surface` has been searched across raw and DOM, with present/absent recorded and evidence lines captured for every present vector.

### Step 4 — Deobfuscate concealment audit
Reveal hidden, obfuscated, or stego content.

Check `REFERENCE.md#concealment`:

- Hidden render: `display:none`, `visibility:hidden`, `opacity="0"`, `width/height="0"`, off-canvas `x/y` < -1000 or > viewBox*3, tiny 1x1 paths
- Encoding: hex/numeric character entities, double-encoded entities, base64 blocks inside text or attributes
- Bloat: excessive nesting > 20 deep, comment-embedded code, whitespace padding, duplicate defs
- Stego: `<metadata>` with non-standard content, embedded raster with suspicious payload, `<!--` containing `<script`

**Completion criterion:** All concealment checks from reference executed, each with count and example locations. No hidden element remains unclassified as benign or suspicious.

### Step 5 — Provenance trace
Extract origin signals.

- XML prolog, DOCTYPE, comments
- `<metadata>`, `<title>`, `<desc>`
- Creator tool signatures: Illustrator, Inkscape, Figma, Sketch, etc.
- Embedded raster images: extract and note dimensions, format, EXIF if present
- Domain footprint: list all external domains referenced, tally per domain

**Completion criterion:** Every metadata source checked, creator tool identified or marked unknown, external domain list complete with occurrence count. Provenance summary ready.

### Step 6 — Render risk and complexity
Assess performance and bomb potential.

- Metrics: file size, node count, total `d` attribute length, unique vs duplicate paths, filter count, animation count, gradient/pattern count
- Bomb signals: entity expansion factor, 1000+ nested `use`, deeply recursive filters, huge viewBox with tiny details
- Optimization debt: unused defs, empty groups, non-minified precision

**Completion criterion:** All metrics computed and thresholds evaluated per `REFERENCE.md#complexity`. Render risk rated low/medium/high with justification.

### Step 7 — Verdict report
Synthesize to the forensic report.

Use `REPORT_TEMPLATE.md` as structure. Populate:

- Executive verdict: `BENIGN`, `SUSPICIOUS`, `MALICIOUS` with severity 0-10
- IOC list
- Structural summary
- Threat table with line numbers
- Concealment findings
- Provenance
- Complexity and recommendations
- Safe-to-render recommendation

**Completion criterion:** Report file generated containing every finding from Steps 2-6, every threat has a line reference, verdict and severity present, and remediation steps listed. Template sections all filled, none left as placeholder.

## Visual Handling Rule for SVG Images

When input is an image attachment with path `/mnt/data/*.svg`:
1. Do not use visual_grounding as primary. Use `container.view` or python `open()` to read XML text.
2. Render a visual preview for the report using `![svg preview](container:///mnt/data/filename.svg)` only after forensic parsing.
3. If truly raster (png/jpg), then use `container.visual_grounding` to list shapes, then note limitation.

## Information Hierarchy

- This file: steps and completion criteria (primary)
- `REFERENCE.md`: pattern definitions, thresholds, element lists (in-file reference disclosed)
- `REPORT_TEMPLATE.md`: report shape (disclosed)
- `GLOSSARY.md`: leading words defined

Progressive disclosure: only load REFERENCE when you are in Steps 2-6, only load REPORT_TEMPLATE in Step 7.
