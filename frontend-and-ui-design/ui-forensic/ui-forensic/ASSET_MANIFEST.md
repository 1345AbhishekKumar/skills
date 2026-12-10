# ASSET_MANIFEST.md - Asset Generation Rules

Goal: Create bunch of images around products found in landing page for direct use in code.

## Detection
Every distinct product, device, bottle, shoe, UI card, dashboard widget identified in Step 2 counts as object.

## Generation Per Object (3 minimum)
1. Transparent cutout - product isolated on alpha, studio light, shadowless. Use transparent-background-image skill. Output: {slug}_cutout.png
2. Contextual hero plate - product in use / in hero composition, same lighting as source, negative space for copy. Output: {slug}_hero.png
3. Detail macro - close texture, material, button, label. Output: {slug}_macro.png

Optional if relevant:
- {slug}_grid.png - tiled pattern for background
- {slug}_icon.png - simplified icon version

## Technical Rules
- Save all to /mnt/data/resource/
- PNG, 1024x1024 minimum for cutouts, 1920x1080 for hero plates
- No embedded text in cutouts
- Name slugs lowercase, hyphenated
- In Code Blueprint, reference as: <img src="/mnt/data/resource/{slug}_cutout.png" alt="{slug}" />

## Completion Check
File count >= 3 * distinct object count. Every file referenced in report.
