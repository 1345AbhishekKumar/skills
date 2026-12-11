---
name: conversion-reduce-image
description: Convert image formats - use when user wants to change file type (PNG to JPG, HEIC to PNG, WEBP to JPG, SVG to PNG), compress or shrink file size for web or email (lossy or lossless), or switch color profile between RGB for screens and CMYK for printing. Also when another skill needs image transcoding or profile conversion.
---

# Format & File Conversion

Tight, deterministic conversions. Three branches, one ladder.

## Leading Words
- **convert**: change container/type, keep pixels, new extension
- **compress**: shrink bytes to meet size budget, trade quality for bytes
- **profile**: switch color intent, RGB for screens, CMYK for printing

These words anchor both description and execution.

## Steps

All branches share the same spine. Each step ends on a checkable completion criterion.

### Step 1 - Gather
Collect sources and intent.
- source paths from attachments or user paths
- target: format, size budget in KB/MB, or profile
- options: lossy vs lossless, quality, background for alpha

Completion: every input file has a known source path and exactly one target (format OR size budget OR profile), or one clarification asked covering all missing slots. No file left ambiguous.

### Step 2 - Plan
Consult FORMATS.md matrix. Map each input to one operation.

Rules:
- if alpha to JPG, composite onto background (default white) — per FORMATS.md
- if HEIC, require pillow-heif; if SVG, require cairosvg — per FORMATS.md
- for compress, set encoder params that aim for budget
- for profile, set intent and black-point handling — per FORMATS.md

Completion: plan list exists, length equals input count, each entry has source, dest path with correct extension, operation = convert OR compress OR profile, and unsupported pairs are flagged before execution.

### Step 3 - Execute
Run tight loop per plan entry using python_execution with Pillow stack.

For each entry:
- open source, apply profile if needed, then encode to dest
- compress branch loops: encode, check bytes, lower quality or resize, repeat until red

Red signal: bytes <= budget OR quality floor hit. Loop goes red when condition met, not when agent believes it.

Completion: every planned dest exists, size > 0, extension matches target, open succeeds without error, and for compress branch red condition documented.

### Step 4 - Verify & Present
Check against request, then present.

Checks:
- convert: dest format matches requested format via file header
- compress: dest bytes <= budget OR floor reported, and percent saved computed
- profile: dest mode/profile matches target (RGB, CMYK) via Pillow info

Completion: verification table produced for every output (source, dest, before bytes, after bytes, format, profile, saved %), and download links/files provided. No output left unverified.

## Reference — In-Skill (every branch needs this)

- Always write to new file, suffix target extension, never overwrite source in place
- Preserve EXIF orientation on convert, strip on compress only if user asked for web
- For lossy JPG/WEBP, default quality 85, floor 40 unless user overrides — single source in FORMATS.md
- Report savings: (before - after)/before

## External Reference — Disclosed

- **FORMATS.md**: full conversion matrix, encoder deps, quality presets, alpha handling, profile intents. Load when Step 2 Plan fires.
- **GLOSSARY.md**: definitions of convert, compress, profile, tight, red, budget.

Progressive disclosure test: only branches needing format specifics reach FORMATS.md. Every run needs Steps, so Steps stay inline.
