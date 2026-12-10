# Reference — Customizable HTML Preview

Disclosed reference, loaded only when Step 2-5 need it.

## Inventory Schema

```ts
type InventoryItem = {
  cid: string // data-cid
  selector: string // e.g. "div.hero > h1:nth-child(1)"
  type: "text" | "image" | "mascot" | "svg" | "container"
  currentValue: string // text content or src
  editableProps: ("text" | "fontSize" | "color" | "background" | "src" | "padding" | "radius")[]
  initial: { text?: string, fontSize?: string, color?: string, src?: string }
}
```

Rule: every text node = type:text. Emoji or inline svg mascot = type:mascot.

## Controls Spec

- fontSize: slider 4 to 100, step 1, unit px, live preview. Must support 4px to 10px example.
- color: native color input + hex field
- text: textarea for text type, input for short
- src: file input + url input, preview thumb
- padding, radius: slider 0-64px

## Resize Spec

- Presets: 375 (Mobile), 768 (Tablet), 1024 (Laptop), 100% (Full)
- Drag handle: right edge, cursor col-resize, min 320px
- Show live width px in header

## Mutation Log Schema

```ts
type Mutation = {
  cid: string
  selector: string
  property: "text" | "fontSize" | "color" | "background" | "src" | "padding" | "radius" | "fontWeight"
  oldValue: string
  newValue: string
  timestamp: number
}
```

## Checkout JSON Schema

```json
{
  "meta": {
    "source": "pasted | file path | artifact",
    "timestamp": "ISO string",
    "viewportWidth": 768,
    "totalChanges": 12
  },
  "changes": [Mutation],
  "finalHtml": "<html>...</html>"
}
```

Export actions:
- Copy JSON button
- Download `customizations.json`
- Download `final.html`

## Implementation Notes

- Use data-cid injection before render
- Selection: on click, setSelectedCid, highlight outline 2px dashed
- Track oldValue on first edit only, preserve it
- Serialize finalHtml from live DOM ref, not state string
- No external backend, all client-side
