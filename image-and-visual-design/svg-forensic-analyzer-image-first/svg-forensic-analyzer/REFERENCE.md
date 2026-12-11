# Reference — SVG Forensic Analyzer

Disclosed reference for `SKILL.md`. Load only when needed.

## dissection
Full element inventory to count:

Core: `svg, g, defs, symbol, use, path, rect, circle, ellipse, line, polyline, polygon, text, tspan, textPath, image, foreignObject, switch, a`
Paint: `linearGradient, radialGradient, pattern, clipPath, mask, filter, fe* (feGaussianBlur, feDropShadow, etc.)`
Animation: `animate, animateMotion, animateTransform, set`
Meta: `title, desc, metadata`
Script: `script`

For each, record count and max depth occurrence.

## threat-surface

### Active code vectors — check raw and DOM
- `<script` tag, any case, any namespace
- Event handlers regex: `\bon\w+\s*=` — `onload, onclick, onerror, onbegin, onend, onrepeat, onfocusin, onfocusout, onmouseover, onmouseout, onmousemove`
- `javascript:` URI in href, xlink:href, action, begin
- `<foreignObject` — if contains `<html`, `<iframe>`, `<script>`, `<object>`, `<embed>`
- `<iframe`, `<object`, `<embed`, `<form`
- `href` or `xlink:href` starting `http://`, `https://`, `//`, `data:text/html`, `data:application/xhtml`, `data:application/javascript`, `data:text/javascript`
- `<image` with external href
- CSS `url(javascript:`, `@import`, `behavior`
- `animate` where `attributeName` is `href`, `xlink:href`, or `src`

Risk: `script` and `foreignObject+script` = critical, event handlers = high, external image = medium, data URI svg = high.

### Externalization
List every URI. Classify internal `#id` vs external. Extract domain via URL parse. Tally.

### Entity expansion
- `<!DOCTYPE` with `<!ENTITY`
- Entity count > 5 or entity referencing entity
- Billion laughs signature: entity expanding > 10x

## concealment

- Hidden: `display="none"`, `style*="display:none"`, `visibility="hidden"`, `opacity="0"` or `opacity="0.0"`, `width="0" height="0"`, `style*="opacity:0"`
- Off-canvas: x or y < -3000 or > 5000, or > 3x viewBox width/height outside
- Micro: path where `d` length < 10 but inside group with event handler, or 1x1 rect with opacity 0
- Encoding: `&#x`, `&#`, presence > 20 entities, `%3C` `%3E`, base64 string > 100 chars matching `^[A-Za-z0-9+/=]+$` inside attribute or text node
- Bloat: depth > 25, nested `<g>` > 15 without attributes, comments > 500 chars, comments containing `<`, `>`, `eval`, `fromCharCode`
- Duplicate defs: same `d` or same filter defined > 3 times

## provenance
Creator fingerprints:
- `Adobe Illustrator` — `i:extraneous`, `Adobe`, generator in comment
- `Inkscape` — `inkscape:`, `sodipodi:`
- `Figma` — `figma`, `width="... Figma"`
- `Sketch` — `sketch:type`
- `Excalidraw`, `Draw.io` — check metadata

## complexity

Metrics and thresholds:
- File size: <50KB low, 50-500KB medium, >500KB high, >2MB bomb risk
- Nodes: <200 low, 200-1000 medium, >1000 high
- Total path data length: <10k low, 10k-100k medium, >100k high
- Filters: 0-2 low, 3-6 medium, >6 high
- Animations: 0 low, 1-3 medium, >3 high
- Use depth: recursion > 10 or total expanded nodes > 5000 = high
- Entity expansion factor: <2x low, 2-10x medium, >10x high/critical

Render risk synthesis:
- low = safe to render inline
- medium = render sandboxed
- high = do not render without sanitization
