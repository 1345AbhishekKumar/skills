---
name: ui-forensic
description: Forensic teardown when user provides image of hero section, landing page, dashboard, or any UI design and wants crime-scene style analysis, detailed report, or assets extracted for code.
---

A skill exists to wrangle determinism out of a subjective image. The root virtue is Predictability - same process every run, not same output.

This skill is built around one leading word: forensic.

## Steps

### 1. Evidence Lock
Lock the image as evidence. Record dimensions, density, crop, source, user intent, and assumed viewport.
Completion criterion: evidence entry exists with image hash/dimensions and stated user intent captured. Checkable: log present.

### 2. Forensic Scan
Run relentless forensic sweep per CHECKLIST.md. Use visual_grounding to point to every distinct object, product, CTA, and section. Tag layout, hierarchy, typography, color, spacing, components, copy, psychology, accessibility.
Completion criterion: every CHECKLIST.md item for this branch checked, every distinct visual object has a grounding point. Exhaustive: no checklist item skipped.

### 3. Deconstruction
Translate visual evidence to structural blueprint. Build component tree, grid system, spacing tokens, state map, responsive behavior.
Completion criterion: every evidence item from Step 2 has a code role assigned in component inventory. Checkable: inventory count matches evidence count.

### 4. Forensic Report
Write forensic report per REPORT_TEMPLATE.md. Maintain forensic voice - evidence, autopsy, verdict. Capture every single thing.
Completion criterion: report contains all 11 mandatory sections and no section is empty. Checkable: section headers present.

### 5. Asset Extraction
Generate asset bunch per ASSET_MANIFEST.md. Product cutouts use transparent background. Contextual variants for hero use. Save to /mnt/data/resource/ and reference in report.
Completion criterion: every distinct product/object identified in Step 2 has transparent cutout + 2 contextual variants in /mnt/data/resource/. Checkable: file count >= 3 * object count.

References:
- Scan rules -> ./CHECKLIST.md
- Report structure -> ./REPORT_TEMPLATE.md
- Asset rules -> ./ASSET_MANIFEST.md
- Terms -> ./GLOSSARY.md
