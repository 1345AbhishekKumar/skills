---
name: customizable-html-preview
description: Use when the user wants to customize HTML, make any text/mascot/image/style editable, resize website preview, or checkout changes as JSON. Also when user says edit HTML live, tweak landing page, make preview customizable, or show diff of edits.
---

# Customizable HTML Preview

This skill turns static HTML into a live customizable preview.

## Leading Words

- **customize** — make every DOM node live-editable with stable IDs and controls
- **resize** — drag or preset viewport width for responsive check
- **checkout** — export JSON of every mutation

Repeated through steps to anchor execution and invocation.

## Steps

### Step 1: Acquire source
Resolve exactly one HTML source in this order: explicit `container://` path > pasted HTML string > current artifact preview HTML.
Normalize to a single root document. Inject stable `data-cid` ids.

**Completion criterion:** One non-empty HTML document resolved, every element has a `data-cid`, no duplicate ids. You can list the source path or character count.

### Step 2: Inventory customizables
Parse for exhaustive inventory.

- text nodes (including mascots as inline emoji/svg/text)
- images, SVGs, backgrounds
- styles: font-size, color, font-weight, spacing, border-radius
- layout blocks

Create inventory table: `cid | type | current value | editable properties`.

**Completion criterion:** Every text node and visual asset from Step 1 appears in inventory with type and current value. Zero orphaned elements. See REFERENCE.md for inventory schema.

### Step 3: Build customizable preview artifact
Build React artifact via `create_web_artifact_agent`.

Must include:
1. **Resize layer**: draggable edge + presets [375px, 768px, 1024px, 100%], width label live
2. **Customize layer**: click any element to select; side panel shows:
   - text content input (if text)
   - font-size slider 4px to 100px (requirement: 4px to 10px example must work)
   - color, background, font-weight, padding controls
   - image/src replace for mascot/img/svg
3. Every inventory item has a control. Content is contentEditable as fallback.

**Completion criterion:** Artifact builds, preview renders, selecting any element shows its controls, resize handle changes preview width smoothly, font-size 4px-10px changes apply instantly. No locked text.

### Step 4: Track mutations
On each edit, push to mutation log: `{ cid, selector, property, oldValue, newValue, timestamp }`.
Use observer, not manual list.

**Completion criterion:** Every user edit from Step 3 creates one log entry. Log is exhaustive and ordered. OldValue captured before first edit.

### Step 5: Checkout
Add persistent **Checkout** button (bottom-right). On click:
- Generate JSON: `{ meta: { source, timestamp, viewportWidth }, changes: [...log], finalHtml: serialized }`
- Show in modal with copy and download buttons
- No backend needed

**Completion criterion:** Checkout button visible in artifact, click produces valid JSON containing all entries from Step 4, finalHtml reflects live preview, copy/download works. See REFERENCE.md for JSON schema.

## In-file Reference

- Never lock text. Make every node editable.
- Keep edit panel contextual to selected `cid`.
- Prefer positive prompts: "make text editable" not "don't lock text".

## Context Pointers

- For leading word definitions and failure modes, see GLOSSARY.md
- For inventory schema, mutation JSON schema, and control specs, see REFERENCE.md
