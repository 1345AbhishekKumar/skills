# REPORT_TEMPLATE.md - Forensic Report Structure

Produce report in this exact order. No empty sections.

### 1. Executive Summary
One paragraph verdict - what works, what fails, highest leverage fix.

### 2. Evidence Log
- Source image, dimensions, resolution, branch type, assumed viewport
- Evidence ID and timestamp

### 3. Layout Autopsy
- Grid, alignment, white space, eye path diagram description
- Include visual_grounding points for key sections

### 4. Visual Hierarchy Map
- Focal order 1-2-3, contrast ladder, depth map

### 5. Typography Forensics
- Family stack, scale table, violations

### 6. Color Forensics
- Palette table with HEX, usage, contrast ratio
- 60-30-10 breakdown

### 7. Spacing & System
- Base unit, rhythm table, inconsistency list

### 8. Component Inventory
| Component | Count | States | Code Role | Notes |
| --- | --- | --- |

### 9. Copy & Persuasion Psychology
- Headline teardown, value prop, psychological triggers

### 10. Conversion & Accessibility Risk
- Conversion strengths, risks, accessibility failures with severity

### 11. Code Blueprint + Asset Manifest
- Tokens, component tree, responsive plan
- List of generated assets with paths:
  - /mnt/data/resource/{product}_cutout.png - transparent
  - /mnt/data/resource/{product}_hero.png - contextual
  - /mnt/data/resource/{product}_macro.png - detail
- Usage snippet for code

### 12. Verdict & Next Actions
- 3 fixes ranked by impact, 3 preserves
