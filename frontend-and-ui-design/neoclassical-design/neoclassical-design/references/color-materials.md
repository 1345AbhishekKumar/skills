# Color and Materials Reference

## Palette Logic

The palette should feel derived from physical materials rather than synthetic UI colors.

Common roles:

- warm ivory or cream → dominant field
- deep charcoal → primary text
- stone grey → secondary hierarchy
- muted earth → supporting surfaces
- restrained brass/gold → accent

## Example Tokens

```css
:root {
  --nc-bg: #F8F5F2;
  --nc-ink: #1E1915;
  --nc-muted: #5A524B;
  --nc-accent: #C9A85C;
  --nc-rule: rgba(30, 25, 21, 0.12);
}
```

These are starting values, not mandatory constants.

## Gold Discipline

Gold should function as a highlight.

Good uses:

- thin rules
- tiny symbols
- restrained border details
- selective emphasis
- small interactive states

Bad uses:

- large gold backgrounds
- glowing gold gradients
- gold text everywhere
- metallic effects on every component

## Material Discipline

Material texture should clarify physicality or provide atmosphere.

Do not stack marble, brass, grain, leather, and parchment effects without a compositional reason.
