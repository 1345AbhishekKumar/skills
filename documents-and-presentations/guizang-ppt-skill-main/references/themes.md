# Theme Presets (Themes)

5 curated theme color palettes to preserve the aesthetic of "Editorial Magazine × Electronic Ink". **Custom user hex values are not allowed—incorrect color matching instantly destroys visual aesthetics**; choose only from the presets below.

---

## How to Use

1. Ask the user which palette they prefer (or recommend one based on the content)
2. Open the `<style>` block in `assets/template.html`
3. Locate the `:root{` block at the beginning
4. **Completely replace** the lines annotated with "Theme Colors" (`--ink` / `--ink-rgb` / `--paper` / `--paper-rgb` / `--paper-tint` / `--ink-tint`)
5. All other CSS references `var(--...)` and requires no further changes

---

## 🖋 Ink Classic (Monocle Default)

**Best for**: Universal talks, commercial launches, tech products; a safe default choice for any scenario.
**Vibe**: Pure ink black + warm rice white; strongest editorial feel in the style of Monocle / Apricot / A Book Apart.

```css
--ink:#0a0a0b;
--ink-rgb:10,10,11;
--paper:#f1efea;
--paper-rgb:241,239,234;
--paper-tint:#e8e5de;
--ink-tint:#18181a;
```

---

## 🌊 Indigo Porcelain

**Best for**: Tech / research / data presentations, engineering culture, deep technical content, developer keynotes.
**Vibe**: Deep indigo blue + porcelain white; calm, rational, and profound, like academic journals or indigo porcelain.

```css
--ink:#0a1f3d;
--ink-rgb:10,31,61;
--paper:#f1f3f5;
--paper-rgb:241,243,245;
--paper-tint:#e4e8ec;
--ink-tint:#152a4a;
```

---

## 🌿 Forest Ink

**Best for**: Nature / sustainability / culture / non-fiction content, outdoor brands, environmental themes.
**Vibe**: Deep forest green + ivory; steady with organic breathing room, reminiscent of vintage *National Geographic*.

```css
--ink:#1a2e1f;
--ink-rgb:26,46,31;
--paper:#f5f1e8;
--paper-rgb:245,241,232;
--paper-tint:#ece7da;
--ink-tint:#253d2c;
```

---

## 🍂 Kraft Paper

**Best for**: Nostalgic / humanities / reading / history / literature talks, indie magazines, artisanal brands.
**Vibe**: Deep brown + warm cream; like kraft envelopes or vintage notebooks—warm and storied.

```css
--ink:#2a1e13;
--ink-rgb:42,30,19;
--paper:#eedfc7;
--paper-rgb:238,223,199;
--paper-tint:#e0d0b6;
--ink-tint:#3a2a1d;
```

---

## 🌙 Dune

**Best for**: Art / design / creative / fashion talks, gallery handbooks, aesthetics-first private salons.
**Vibe**: Charcoal gray + sand; restrained, sophisticated, and neutral, like desert twilights or architectural monographs.

```css
--ink:#1f1a14;
--ink-rgb:31,26,20;
--paper:#f0e6d2;
--paper-rgb:240,230,210;
--paper-tint:#e3d7bf;
--ink-tint:#2d2620;
```

---

## Recommended Selection Guide

| If the content is... | Recommended Theme |
|---|---|
| Unsure / First time using | 🖋 Ink Classic |
| AI / Tech / Product Launches | 🌊 Indigo Porcelain |
| Content / Industry Observations / Culture | 🌿 Forest Ink |
| Book Reviews / Lifestyle / Humanities | 🍂 Kraft Paper |
| Design / Art / Branding | 🌙 Dune |

---

## Switching Principles

- **Use only one theme per deck**; do not switch colors mid-presentation
- Default WebGL shader colors (titanium dispersion / silver fluid) work with all 5 themes
- `currentColor`-driven borders and icons automatically adapt to the section's text color with no extra adjustments
- Once a theme is selected, `<title>` text and `chrome` copy can reinforce that theme's aesthetic (e.g., "Vol.03 · Autumn" for Kraft Paper)

## ❌ What NOT to Do

- ❌ **Do not mix and match** (e.g., ink from Ink Classic, paper from Dune)—this ruins visual balance
- ❌ **Do not accept arbitrary user hex values**—politely decline and display the 5 presets
- ❌ **Do not edit colors scattered throughout template.html**—all colors use variables; changing `:root` in one place is sufficient

After selecting a theme, confirm to the user: "Using 🖋 Ink Classic / 🌊 Indigo Porcelain..." and note it in project records for consistent iteration.
