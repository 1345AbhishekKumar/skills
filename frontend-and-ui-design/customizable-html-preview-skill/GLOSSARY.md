# Glossary — Customizable HTML Preview

This is disclosed reference for `customizable-html-preview`. Defines leading words.

## Predictability
Same process every run: acquire > inventory > build preview > track > checkout. Output varies, process does not.

## Leading Words

### Customize
Make every DOM node live-editable. Means: assign stable data-cid, expose text/image/style controls, enable contentEditable fallback. Recruit prior: Figma-style select-to-edit.

### Resize
Viewport width is a live variable. Means: draggable edge, preset buttons, label, no reload on resize. Recruit prior: responsive preview.

### Checkout
Export exhaustive diff. Means: JSON with meta, changes array, finalHtml. Recruit prior: git diff checkout.

## Failure Modes for this Skill

### Premature Completion
Ending inventory before every node has cid. Defence: sharpen completion criterion to "every text and visual asset has cid". Hide Step 3 until criterion met.

### Sprawl
Adding extra panels, dashboards, auth. Cure: information hierarchy. Push optional controls to REFERENCE.md, keep Steps lean.

### No-Op
"We should be thorough when editing". No-op, model already thorough. Use "exhaustive inventory" with checkable criterion.

### Negation
"Don't leave text uneditable". Names the failure. Replace with positive: "Make every text editable".
