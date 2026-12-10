# CHECKLIST.md - Forensic Checklist (Disclosed Reference)

## Branch Filter
Apply only relevant sections per branch:
- hero: Layout, Hierarchy, Typography, Color, Copy Psychology, Conversion
- landing page: All sections
- dashboard: Grid, Data Density, Component Inventory, Spacing, Accessibility, Code Blueprint
- generic UI: All sections

## 1. Layout Autopsy
- grid type (12-col, 8-col, free), alignment axis, containment
- Z-pattern / F-pattern / radial, eye path entry and exit
- white space ratio, symmetry vs intentional asymmetry, breaks
- above-the-fold evidence, section dividers

## 2. Visual Hierarchy Forensics
- focal point, size contrast ladder, weight contrast, color contrast
- depth layers - shadows, blur, z-index, elevation
- grouping - proximity, enclosure, connection

## 3. Typography Forensics
- families, scale (h1-h6, body), weight ladder, line height, tracking
- hierarchy violations, readability at distance
- pairing logic, fallback stack suggestion

## 4. Color Forensics
- extract hex palette (primary, secondary, accent, neutrals)
- 60-30-10 distribution, semantic use (error, success, CTA)
- contrast ratios (WCAG), gradient evidence, color psychology

## 5. Spacing System
- base unit (4pt / 8pt), padding rhythm, margin rhythm
- inconsistency log, collapse risk, breathing room

## 6. Component Inventory
- list every button, card, input, nav, badge, icon, image container
- states: default, hover, active, disabled, focus
- reusability score, variant count

## 7. Copy & Persuasion Psychology
- headline formula, subheadline support, value prop clarity
- social proof, urgency, authority, friction words
- tone, reading level, CTA verb strength

## 8. Conversion Forensics
- CTA placement, count, hierarchy, contrast, affordance
- trust signals, testimonial placement, guarantee
- friction points, form length, visual cueing to CTA

## 9. Accessibility Autopsy
- contrast failures, hit area <44px, text <12px
- hierarchy for screen readers, alt text need, focus order

## 10. Performance Forensics
- image weight estimate, shadow cost, blur cost
- CSS vs image opportunity, icon font vs SVG

## 11. Code Blueprint
- tailwind tokens, flex/grid mapping, responsive breaks
- component decomposition for React/Next.js, props needed
