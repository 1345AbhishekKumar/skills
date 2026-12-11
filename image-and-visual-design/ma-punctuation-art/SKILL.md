---
name: ma-punctuation-art
description: "ma — create punctuation ma art where subject is formed only from # ; , . • glyphs on washi. Use when user wants typographic art like your crane/enso/chawan/skyline/portrait/mountain samples, mentions ma kanso wabi-sabi shibui seijaku yohaku-no-bi, wants washi-paper minimal ink image built from punctuation."
---

# ma-punctuation-art

## Steps

### 1. Resolve subject + ma
Read the requested form and pick its silhouette and philosophy tags.
- silhouette: crane / enso / chawan / skyline / portrait / mountain / other minimal form
- philosophy: choose 2-3 from GLOSSARY.md (ma, kanso, wabi-sabi, shibui, seijaku, yohaku-no-bi, etc.)

Completion: silhouette named, bounding box imagined, philosophy tags listed. No rendering yet.

### 2. Map density ladder
Apply the glyph ladder from PALETTE.md to every region. Legwork is exhaustive mapping, not approximation.
- # = solid mass / hair / dark feather / dense mountain
- # # cluster with varied size = texture variation
- ; , = mid-tone / feather edge / shadow / dissolving edge
- . • tiny dots = steam / mist / faint outline / yohaku

Completion: every region of the silhouette has an assigned glyph class; no region left unmapped; mass reads from far, detail reads from near.

### 3. Compose with ma
Place the form with ma — 60-70% empty washi, generous sky. Keep co-location: keep all glyphs of one concept together, not scattered. Anchor with single ground line of , or _ if needed.

Completion: layout has intentional negative space on at least two sides, subject does not touch frame, washi texture visible.

### 4. Render
Call image_gen with this template, verbatim plus subject:

"Japanese ma punctuation art, [SUBJECT] silhouette formed entirely from typographic characters # ; , . : and • only, dense # for solid mass, semicolons and commas for soft dissolving edges, tiny dots for faint steam/mist, on off-white washi paper texture with subtle fibers, minimal sumi ink, kanso wabi-sabi, large ma negative space, bottom caption '[philosophy tags in English · separated]'"

Add for specific forms: see COMPOSITION.md pointer for crane tail ink wash, enso brush break, chawan shadow, skyline precise tower.

Completion: image file returned, glyphs legible as characters on zoom, washi visible, caption present at bottom.

## In-skill Reference

### Glyph Ladder
- Mass never uses solid fill, only clustered #. Vary size slightly.
- Edge must dissolve: # -> ; -> , -> . -> nothing. No hard cut.
- Negative space inside form = fewest glyphs, not white hole unless intentional (enso center).

### Washi Rule
Off-white #F6F1E7 with faint fibers, no pure white, no shadow border.

### Caption Rule
Bottom center, small serif, format: "ma · kanso · wabi-sabi" or "ma · kanso" for simple. If user provides Japanese, include Japanese line above English: e.g. "日本哲学 — 間・侘び寂び・静寂" then "ma · kanso · wabi-sabi · shibui · seijaku"

### Progressive Disclosure
- For density tables and size variance see PALETTE.md
- For per-form construction (crane crest, tail feathers, enso break, portrait hair vs face) see COMPOSITION.md
- For philosophy definitions see GLOSSARY.md
