# Swiss International Style · Theme Presets (Swiss Themes)

4 high-contrast color palettes based on Swiss International Typographic Style (Swiss Style). **Each palette adheres to the minimalist principle of "sophisticated neutral gray/white background + a single high-saturation highlight color"**—this is the soul of Swiss style; mixing multiple highlight colors is strictly prohibited.

---

## How to Use

1. Ask the user which palette they prefer (or recommend one based on content)
2. Open the `<style>` block in `assets/template-swiss.html`
3. Locate the `:root{` block at the beginning
4. **Completely replace** all variables annotated with "Theme Colors": `--paper` / `--paper-rgb` / `--ink` / `--ink-rgb` / `--grey-1` / `--grey-2` / `--grey-3` / `--accent` / `--accent-rgb` / `--accent-on`
5. All other CSS references `var(--...)` and requires no further changes

---

## 🔵 Klein Blue (IKB · International Klein Blue)

**Best for**: General presentation contexts, commercial keynotes, AI/tech products, design talks. The most classic Swiss style palette; infallible.
**Vibe**: Pure off-white background + IKB Klein Blue; hyper-calm, rational, and academic, evoking Helvetica Forever or Massimo Vignelli monographs.

```css
--paper:#fafaf8;
--paper-rgb:250,250,248;
--ink:#0a0a0a;
--ink-rgb:10,10,10;
--grey-1:#f0f0ee;
--grey-2:#d4d4d2;
--grey-3:#737373;
--accent:#002FA7;
--accent-rgb:0,47,167;
--accent-on:#ffffff;
```

**Key Guidelines**:
- IKB is a high-saturation deep blue with massive visual impact on large solid blocks (such as `.accent-block`)
- Use blue for KPI numbers with the `.accent` class, but avoid saturating the entire slide with blue—overuse cheapens the aesthetic
- Recommended to alternate with `dark` theme slides; IKB highlights on black backgrounds look equally sophisticated

---

## 🟡 Lemon Yellow (Lemon · Cadmium Yellow)

**Best for**: Youth, sports, retail, consumer products, high-energy topics, Y2K retro-modern design.
**Vibe**: Light cream-white background + lemon yellow; bright, vibrant, and cautionary, reminiscent of IKEA or Beck Design visual languages.

```css
--paper:#fafaf8;
--paper-rgb:250,250,248;
--ink:#0a0a0a;
--ink-rgb:10,10,10;
--grey-1:#f0f0ee;
--grey-2:#d4d4d2;
--grey-3:#737373;
--accent:#FFD500;
--accent-rgb:255,213,0;
--accent-on:#0a0a0a;
```

**Key Guidelines**:
- Lemon yellow is a light high-saturation color, so **`.accent-on` must use pure black** (not white) to maintain readability
- Never place white text on yellow blocks—it loses contrast and becomes unreadable
- Lemon yellow works most powerfully as single-character highlights (`.mark` / `.underline-accent`)

---

## 🟢 Lemon Green (Lemon Green · Highlighter Green)

**Best for**: Ecology, sustainability, health, frontier tech, Gen-Z brands, AI startups.
**Vibe**: Light cream-white background + fluorescent lemon green; futuristic, youthful, and contemporary, like Acne Studios or Off-White visuals.

```css
--paper:#fafaf8;
--paper-rgb:250,250,248;
--ink:#0a0a0a;
--ink-rgb:10,10,10;
--grey-1:#f0f0ee;
--grey-2:#d4d4d2;
--grey-3:#737373;
--accent:#C5E803;
--accent-rgb:197,232,3;
--accent-on:#0a0a0a;
```

**Key Guidelines**:
- Like yellow, fluorescent green is light, so **`.accent-on` must use pure black**
- Renders more vibrantly on screen than print, ideal for projected slide decks
- Highly recommended for "emerging technology" and "future" themes

---

## 🟠 Safety Orange

**Best for**: Industrial, cautionary, sports, construction, automotive engineering, and "alert/critical" slides in tech keynotes.
**Vibe**: Light cream-white background + safety orange; industrial, urgent, strong visual anchor, evoking Saul Bass posters or Highway Gothic signage.

```css
--paper:#fafaf8;
--paper-rgb:250,250,248;
--ink:#0a0a0a;
--ink-rgb:10,10,10;
--grey-1:#f0f0ee;
--grey-2:#d4d4d2;
--grey-3:#737373;
--accent:#FF6B35;
--accent-rgb:255,107,53;
--accent-on:#ffffff;
```

**Key Guidelines**:
- Orange sits between light and dark; **white text is readable but should be bolded** (`font-weight:600` or above)
- Carries a strong industrial vibe, perfect for slides discussing "warnings", "decisions", or "inflection points"
- Avoid full-screen `.accent` mode with orange as it can be overly harsh; use for localized highlights

---

## Recommended Selection Guide

| If the content is... | Recommended Theme |
|---|---|
| Unsure / First time / AI / Tech / Design | 🔵 Klein Blue (IKB) |
| Youth, Energy, Consumer, Retail | 🟡 Lemon Yellow |
| Ecology, Future, Gen-Z, Frontier Tech | 🟢 Lemon Green |
| Industrial, Alert, Automotive, Urgency | 🟠 Safety Orange |

---

## Switching Principles

- **Use only one theme per deck**; do not switch accent colors mid-deck
- Grayscale variables (`--grey-1/2/3`) are identical across all 4 themes and do not need tweaking
- The WebGL grid background automatically reads the `--accent` variable, casting a subtle highlight near the cursor during transitions
- Once a theme is chosen, reinforce its semantic tone in the chrome copy (e.g., IKB with `International / Helvetica`, Lemon Yellow with `Active / Living`)

---

## ❌ What NOT to Do

- ❌ **Do not mix and match** (e.g., using both IKB Blue and Lemon Yellow as highlights)—this directly violates the Swiss "single anchor color" principle
- ❌ **Do not accept arbitrary user hex values**—politely decline and display the 4 presets
- ❌ **Do not modify grayscale variables**—`--paper` / `--grey-1/2/3` / `--ink` are unified across themes; change only the accent
- ❌ **Do not use gradients**—Swiss style rejects all gradients; all color blocks must be flat and solid
- ❌ **Do not add shadows / rounded corners / opacity to accents**—sharp right angles, solid colors, and opacity:1 are hard Swiss rules

---

## About Grayscale (Unified Across Themes)

| Variable | Value | Purpose |
|---|---|---|
| `--paper` | `#fafaf8` | Primary background (ultra-light warm white) |
| `--grey-1` | `#f0f0ee` | Light gray background (used for `.grey-block` / container fills) |
| `--grey-2` | `#d4d4d2` | Medium gray (dividers, borders) |
| `--grey-3` | `#737373` | Dark gray (supporting copy / meta) |
| `--ink` | `#0a0a0a` | Primary text color (near-black) |

This grayscale palette is color-calibrated to be sophisticated and non-competing under any accent color. **Do not** change to pure white (`#fff`) or pure black (`#000`)—that destroys the restrained texture of the Swiss aesthetic.

---

After selecting a theme, inform the user: "Using 🔵 Klein Blue / 🟡 Lemon Yellow..." and record it in deck project notes to maintain consistency throughout future iterations.
