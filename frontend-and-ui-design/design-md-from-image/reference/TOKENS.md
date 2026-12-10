# Token Schemas — Reference for design-md-from-image
 
Full YAML schema and worked example for each layer in the Analysis Protocol. Open the section matching your current step; you don't need the rest.
 
## Contents
 
- [Token Schemas — Reference for design-md-from-image](#token-schemas--reference-for-design-md-from-image)
  - [Contents](#contents)
  - [Colors](#colors)
  - [Gradients](#gradients)
  - [Typography](#typography)
  - [Spacing](#spacing)
  - [Grid](#grid)
  - [Shadows](#shadows)
  - [Borders](#borders)
  - [Opacity](#opacity)
  - [Z-Index](#z-index)
  - [Rounded](#rounded)
  - [Motion](#motion)
  - [Layout Structure](#layout-structure)
  - [Components](#components)
  - [Color Schemes](#color-schemes)
  - [Output File Structure](#output-file-structure)
---
 
## Colors
 
Format: hex `#RRGGBB`. If uncertain → best inference + `# ~approx` (per Uncertainty handling in SKILL.md).
 
**Required:**
- `primary` — dominant brand / text color
- `secondary` — supporting UI color (borders, captions, metadata)
- `tertiary` — accent / CTA / interactive highlight
- `neutral` — surface or base background
**Extract additionally if present:**
- `surface` — card or panel background
- `surface-variant` — alternate surface (e.g. input background)
- `on-primary` — text/icon on primary-colored backgrounds
- `on-surface` — body text on surface
- `error` — destructive / validation fail color
- `success` — confirmation / positive state
- `warning` — caution state
- `info` — informational state
- `muted` — disabled or de-emphasized text
- `overlay` — scrim / modal backdrop color
- `border` — default stroke color
- `border-focus` — focused element stroke
---
 
## Gradients
 
For each gradient: `type` (linear/radial/conic), `angle` (degrees, for linear), `stops` (array of `{color, position}`), `usage` (where it appears).
 
```yaml
gradients:
  hero-bg:
    type: linear
    angle: 135deg
    stops:
      - color: "#1A1C1E"
        position: 0%
      - color: "#2E3440"
        position: 100%
    usage: hero section background  # ~approx
```
 
If no gradients are visible, note "flat color system — no gradients used" in prose instead of an empty block.
 
---
 
## Typography
 
**Common levels to look for:** `display`, `h1`–`h4`, `body-lg`/`body-md`/`body-sm`, `label-lg`/`label-md`/`label-sm`, `caption`, `overline`, `code`, `button`, `link`.
 
**Per level, extract:**
- `fontFamily` — name if identifiable; otherwise describe + `# ~approx`
- `fontSize` — in px, estimated from relative scale
- `fontWeight` — numeric (300 / 400 / 500 / 600 / 700 / 800 / 900)
- `lineHeight` — unitless multiplier preferred (1.1, 1.5, 1.6)
- `letterSpacing` — in em (`-0.02em`, `0`, `0.08em`)
- `textTransform` — if uppercase/capitalize is used
- `fontFeature` — if ligatures, tabular nums, etc. are visible
**Inference rules:**
- Body text baseline: assume ~16px unless clearly smaller (dense UI → 14px)
- Headline scale: use a modular ratio (1.25× or 1.5× steps) if sizes aren't readable
- Weight: thin stroke = 300, normal = 400, slightly thick = 500, clearly bold = 600–700
- Letter spacing: headlines often tight (−0.02em), labels often wide (0.06–0.1em)
---
 
## Spacing
 
```yaml
spacing:
  base: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  3xl: 64px
  section: 96px
  gutter: 24px
  margin: 32px
```
 
---
 
## Grid
 
```yaml
grid:
  columns: 12
  gutter: 24px
  margin: 32px
  breakpoints:
    mobile: 375px
    tablet: 768px
    desktop: 1280px
    wide: 1440px
  max-width: 1200px
```
 
If it's a sidebar layout, also note: sidebar width (fixed or %), main content area width, whether sidebar collapses on mobile.
 
---
 
## Shadows
 
Per level: `offsetX`, `offsetY` (light source direction), `blur` (softness), `spread` (expansion), `color` (often semi-transparent black or brand tint).
 
```yaml
shadows:
  sm:
    offsetX: 0px
    offsetY: 1px
    blur: 3px
    spread: 0px
    color: "rgba(0,0,0,0.12)"
  md:
    offsetX: 0px
    offsetY: 4px
    blur: 12px
    spread: 0px
    color: "rgba(0,0,0,0.16)"
  lg:
    offsetX: 0px
    offsetY: 12px
    blur: 32px
    spread: -4px
    color: "rgba(0,0,0,0.24)"
  glow:
    offsetX: 0px
    offsetY: 0px
    blur: 24px
    spread: 0px
    color: "rgba(99,102,241,0.4)"
```
 
---
 
## Borders
 
```yaml
borders:
  width:
    thin: 1px
    default: 1px
    thick: 2px
    focus: 2px
  style:
    default: solid
    dashed: dashed
  color:
    default: "{colors.border}"
    focus: "{colors.border-focus}"
    error: "{colors.error}"
    subtle: "rgba(0,0,0,0.08)"  # ~approx
```
 
---
 
## Opacity
 
```yaml
opacity:
  disabled: 0.38
  muted: 0.6
  overlay: 0.72
  scrim: 0.5
  hover: 0.88
```
 
---
 
## Z-Index
 
```yaml
z-index:
  base: 0
  raised: 10
  dropdown: 100
  sticky: 200
  overlay: 300
  modal: 400
  toast: 500
  tooltip: 600
```
 
---
 
## Rounded
 
```yaml
rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 8px
  lg: 12px
  xl: 16px
  2xl: 24px
  full: 9999px
```
 
---
 
## Motion
 
```yaml
motion:
  duration:
    instant: 80ms
    fast: 150ms
    default: 250ms
    slow: 400ms
    deliberate: 600ms
  easing:
    default: cubic-bezier(0.4, 0, 0.2, 1)
    enter: cubic-bezier(0, 0, 0.2, 1)
    exit: cubic-bezier(0.4, 0, 1, 1)
    spring: cubic-bezier(0.34, 1.56, 0.64, 1)
  transitions:
    default: "all 250ms cubic-bezier(0.4, 0, 0.2, 1)"
    color: "color 150ms ease, background-color 150ms ease"
    transform: "transform 250ms cubic-bezier(0.34, 1.56, 0.64, 1)"
```
 
---
 
## Layout Structure
 
Example ASCII wireframe diagram:
 
```
┌─────────────────────────────────────────┐
│  TOPBAR: Logo | Nav Links | CTA | Avatar│
├──────────┬──────────────────────────────┤
│ SIDEBAR  │  MAIN CONTENT AREA           │
│ 240px    │  ┌──────┐ ┌──────┐ ┌──────┐ │
│ Nav tree │  │ Card │ │ Card │ │ Card │ │
│          │  └──────┘ └──────┘ └──────┘ │
│          │  ─────────────────────────── │
│          │  Data Table                  │
└──────────┴──────────────────────────────┘
```
 
---
 
## Components
 
**States to document per component:** `default`, `hover`, `active`/`pressed`, `focus`, `disabled`, `error` (inputs), `loading` (if visible), `selected`/`checked`.
 
**Variants to document:** size (`sm`, `md`, `lg`), style (`primary`, `secondary`, `ghost`, `destructive`, `outline`).
 
**Sub-components to extract:**
- **Inputs**: label, field, helper text, error message, prefix icon, suffix icon, character count
- **Buttons**: label, leading icon slot, trailing icon slot, loader slot
- **Cards**: header, body, footer, image area, action row
- **Selects**: trigger, panel, option, option-hover, option-selected
- **Modals**: backdrop, container, header, body, footer, close button
- **Toasts**: icon, message, action link, dismiss
- **Nav**: item-default, item-active, item-hover, item-with-badge
**Common components to check for:** Buttons, Inputs, Textareas, Selects, Checkboxes, Radio buttons, Toggles, Sliders, Tags/Chips/Badges, Cards, Modals, Tooltips, Toasts, Nav bars, Sidebars, Tabs, Breadcrumbs, Pagination, Tables, List items, Avatars, Progress bars, Spinners, Empty states, Dividers, Accordions, Date pickers.
 
```yaml
components:
  button-primary-md:
    backgroundColor: "{colors.tertiary}"
    textColor: "#FFFFFF"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    paddingX: 16px
    paddingY: 10px
    height: 40px
    borderWidth: 0px
  button-primary-md-hover:
    backgroundColor: "#4F46E5"  # ~approx
  button-primary-md-focus:
    outline: "2px solid {colors.tertiary}"
    outlineOffset: 2px
  button-primary-md-disabled:
    opacity: "{opacity.disabled}"
    cursor: not-allowed
  button-primary-sm:
    backgroundColor: "{colors.tertiary}"
    textColor: "#FFFFFF"
    typography: "{typography.label-sm}"
    rounded: "{rounded.md}"
    paddingX: 12px
    paddingY: 6px
    height: 32px
  button-secondary-md:
    backgroundColor: "transparent"
    textColor: "{colors.primary}"
    borderColor: "{colors.border}"
    borderWidth: "{borders.width.default}"
    rounded: "{rounded.md}"
    paddingX: 16px
    paddingY: 10px
  input-default:
    backgroundColor: "{colors.surface-variant}"
    textColor: "{colors.on-surface}"
    borderColor: "{colors.border}"
    borderWidth: "{borders.width.thin}"
    rounded: "{rounded.md}"
    paddingX: 12px
    paddingY: 10px
    height: 40px
    typography: "{typography.body-md}"
  input-focus:
    borderColor: "{colors.border-focus}"
    borderWidth: "{borders.width.focus}"
  input-error:
    borderColor: "{colors.error}"
  input-disabled:
    opacity: "{opacity.disabled}"
    cursor: not-allowed
  input-label:
    typography: "{typography.label-md}"
    textColor: "{colors.on-surface}"
    marginBottom: 6px
  input-helper:
    typography: "{typography.caption}"
    textColor: "{colors.secondary}"
    marginTop: 4px
  input-error-message:
    typography: "{typography.caption}"
    textColor: "{colors.error}"
    marginTop: 4px
```
 
---
 
## Color Schemes
 
```yaml
color-schemes:
  light:
    background: "#FFFFFF"
    surface: "#F5F5F5"
    on-surface: "#1A1C1E"
    border: "#E0E0E0"
  dark:
    background: "#0F1117"
    surface: "#1E2130"
    on-surface: "#F9FAFB"
    border: "#2E3440"
```
 
If only one mode is visible, extract it and note the other is undefined.
 
---
 
## Output File Structure
 
```
---
version: alpha
name: <Inferred System Name>
description: <One sentence>
colors: ...
gradients: ...
typography: ...
spacing: ...
grid: ...
shadows: ...
borders: ...
opacity: ...
z-index: ...
rounded: ...
motion: ...
components: ...
color-schemes: ...
---
 
# <Design System Name>
 
## Overview
## Colors
## Gradients
## Typography
## Layout
## Grid
## Elevation & Depth
## Borders
## Opacity
## Z-Index
## Shapes
## Motion
## Icons
## Layout Structure
## Components
## Color Schemes        ← only if both modes visible
## Do's and Don'ts
```
 