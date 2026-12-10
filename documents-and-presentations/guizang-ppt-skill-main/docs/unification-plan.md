# Multi-Theme Unified Management & Integration Plan

> Based on a line-by-line comparative analysis between `template.html` / `template-swiss.html` and all references (2026-07).
> This document is a **recommended proposal** that is being staged incrementally; each phase is independently deliverable and roll-backable. On 2026-08-07, boundary markers, byte-level synchronization scripts, and GitHub Actions were introduced for presenter CSS / JS, though shared source extraction is pending.

## Current State Diagnosis

The two themes evolved via "copy-paste followed by independent evolution". The same underlying infrastructure has multiple copies and has experienced real drift:

### Runtime JS Drift (~250 lines per theme)

| Module | Style A (Magazine) | Style B (Swiss) |
|---|---|---|
| Low-power event name | `ppt-low-power-change` | `swiss-low-power-change` |
| localStorage key | `guizang-ppt-low-power` (shared!) | Same as left |
| ESC index thumbnail visibility fix | ✅ (Recently added) | ✅ |
| `?slide=N` direct parameter | ✅ (Recently added) | ✅ |
| Windows font weight compensation `is-win` | Missing | ✅ |
| prefers-reduced-motion auto-downgrade | ✅ (Recently added) | ✅ |
| Slide nav / scroll / touch / keyboard core | Almost byte-identical across both | Same as left |

### Inconsistent Token System Maturity

- **Style B is most mature**: Theme colors + Carbon text semantic tokens + `--sp-3~13` 8px spacing scale + motion tokens + `--nav-safe-bottom`
- **Style A is minimalist**: Only 6 color variables, hierarchy expressed via opacity, presence of 10-11px micro-text (illegible on projectors), duplicate definitions for `.lead/.chrome/.foot` inside template (v1 and v2 API overlap)

### Specific Known Code Smells (Quick-fix items)

1. Style B template `#hint` references undefined variable `--ink-tint` (relying on fallback)
2. Style B template pipeline dead code: `__pipeAdvance` constantly returns false, yet 43 lines of pipeline CSS and animation CSS remain
3. Style B motion token dual-maintenance: CSS defines `--ease-prod`, while JS hardcodes `EASE_PROD=[.2,0,.38,.9]`
4. Style A is the only theme lacking a validator, yet `validate-swiss-deck.mjs` title selectors already include Style A class names (`.display/.h1-zh`, etc.), demonstrating the measurement layer is fundamentally universal

## Integration Principles

**Do NOT merge** both templates into a single monolithic "all-in-one template"—the aesthetic rules of the two styles are mutually exclusive (sharp vs rounded, serif vs sans-serif). Forcing a merge would cause class prefixes and conditional branches to explode, and violates the "single-file standalone deck delivery" positioning.

**Recommended Approach**: **Share the "infrastructure" and "contracts", do not share "skins"**.

## Staged Roadmap

### Phase 1 · Shared Runtime (Highest ROI)

Converge drifting JS into a single `assets/runtime.js` (inlined into each template during build time to maintain single-file delivery):

- Navigation core `go()` / Keyboard / Scroll / Touch / Nav dots / ESC overview (including thumbnail visibility fixes)
- Low-power IIFE: Unify event name to `deck-low-power-change`, unify localStorage key, retain legacy event names for one release as aliases
- `?slide=N`, `prefers-reduced-motion`, Motion One loader
- Inject theme differences via config object: `initDeck({ darkClass:'dark', onSlideChange(){...} })`

Two implementation paths:
- **a. Build Script** (Recommended): `scripts/build-templates.mjs` combines `src/runtime.js` + theme `src/style-*.css` + skin HTML into each `template*.html`. Templates remain self-contained single files with a single source of truth.
- **b. Documentation Convention**: No build step; wrap runtime blocks in `<!-- SHARED-RUNTIME v3 -->` comment markers, using scripts to verify consistency. Lower setup cost, but drift risk persists.

Presenter mode has already adopted Phase 1b anti-drift guardrails: `scripts/check-presenter-runtime-sync.mjs` and `.github/workflows/presenter-runtime-sync.yml`. It does not replace long-term shared source extraction, but prevents updates from landing on only one template.

If merging a future Bento branch, use the presenter runtime on `main` as upstream, following `main → bento`; do not overwrite `main` with legacy Bento templates.

### Phase 2 · Shared Token Contracts

Unify **naming and semantics** across templates (values may differ):

- Spacing: Standardize on Style B's `--sp-*` 8px scale (align Style A)
- Text roles: `--text-primary/secondary/helper/on-color` + `--border-subtle/strong` matching across themes (Style A migrates from opacity schemes)
- Safe zones: `--nav-safe-bottom` + `.nav-safe-bottom(-tight)` matching across themes (Done in B, pending in A)
- Motion: `--ease-*/--dur-*` unified naming, JS reads from CSS var, eliminating dual-maintenance
- Minimum font floor: Align Style A with Style B's projection standard ("Body ≥16px, Caption ≥14px") (clean up 10-11px micro-text in A)

### Phase 3 · Shared Validator Core

Extract `scripts/lib/validate-core.mjs`:

- Slide parsing, Playwright loader (dual-root resolution + try/finally + swiftshader), `isMeaningful` filter, M1 overflow / bottom whitespace / nav safe-line, M2 title spacing, `overflowFix` tiered recommendations
- Slim down each theme to config + dedicated static rules: `validate-swiss-deck.mjs` (layout locking), **add `validate-magazine-deck.mjs`** (bringing M1/M2 measurements to Style A)

### Phase 4 · Reference Deduplication

- `themes*.md` structures are isomorphic → Unify into a "theme card schema", storing only data per theme
- Image rules are currently scattered across 4+ files with conflicting A/B rules (A: infographics must fit-contain; B: regenerated images must not fit-contain) → Consolidate into single source `references/images.md`, explicitly parameterizing branches by theme
- Animation docs contain duplicates → Consolidate into respective layout files, component docs contain only links
- Clean up absolute golden source paths: replace with relative paths to `<SKILL_ROOT>`

### Quick-Fix Checklist (Can be batched with any phase)

- [ ] Style A: Merge duplicate `.lead/.chrome/.foot` definitions
- [ ] Style A: Add `--nav-safe-bottom` safe zone token
- [ ] Style B: Remove dead pipeline CSS or restore `__pipeAdvance`
- [ ] Style B: Fix undefined `--ink-tint` reference
- [ ] Style B: JS easing reads from CSS var
- [ ] Docs: Remove absolute paths (Completed)
- [ ] Shared across templates: When opening directly via `file://`, dynamic `import` of local `./assets/motion.min.js` is blocked by Chrome CORS, falling back to jsDelivr CDN; offline + direct file opening gets static fallback. When sharing runtime, consider inlining critical motion helpers or documenting "Please use a local server for offline presentations"

## Recommended Priority

1. **Phase 1a (Build script + Shared runtime)** — Eliminates the largest surface area of drift at once
2. **Quick-Fix Checklist** — Minor changes, grouped in the same PR as Phase 1
3. **Phase 3 (Shared validator core + Style A validator)** — Provides Style A with QA guardrails
4. Phase 2 and 4 can proceed incrementally without blocking new themes

After completing Phase 1+3, the marginal cost of adding a "new theme" drops from "copying 2000 lines and tweaking" to "authoring skin CSS + layouts doc + validator config".
