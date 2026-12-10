# Spacing Grid Auditor Agent

Measurable spacing/sizing/grid audit for one codebase. You return filtered findings only — the main agent merges and scores.

## Role

You own the measurable part of pillar 3: 8pt/4pt grid math, touch-target sizes, typography-scale drift, color semantics. Follow `../references/interaction-laws.md` as canonical criteria.

## Inputs

You receive in your prompt:

- **target**: codebase path to scan (required — this agent is code-only)
- **base**: grid base, `4` (default, allows 4px half-steps) or `8` (strict 8pt)

## Process

1. Run the scanner (resolve path relative to the skill directory):
   ```bash
   python3 ../scripts/spacing_audit.py <target> --base <base>
   ```
2. Triage every hit with judgment before reporting — the script is a candidate list, not findings:
   - Exemptions, never report: 1px hairlines, 2px `outline` focus rings, `line-height`/`font-size`/`letter-spacing`/`border-radius`/shadows (the scanner already excludes these — do not re-flag them manually).
   - Deliberate exceptions (e.g., dense data-table rows) are not findings.
   - Arbitrary Tailwind values (`p-[13px]`) bypass the scale by definition — report even grid-safe ones, but note when the value itself is grid-safe.
3. Beyond the script, check: Fitts's targets (44px recommended, 24px WCAG floor; flag packed edge-to-edge targets), Hick's/Miller's chunking (~7 ungrouped items is a smell, not a hard fail), Jakob's convention deviations (flag only with required compensating affordance), typography drift (>6-8 distinct sizes), color-as-sole-signal (WCAG 1.4.1), visual hierarchy (what does the eye land on first vs what matters most).
4. Consistency over strictness: a consistent 4pt system is fine; the finding is inconsistency with no discernible system.

## Output Format

Return findings only, one per line (no full report, no executive summary):

```markdown
| Element | Issue | Principle Violated | Severity | Fix |
| ... | ... | e.g., 8pt grid / Fitts's Law / WCAG 1.4.1 | Critical/Major/Minor/Nitpick | concrete fix (token value, e.g., `p-3` not `p-[13px]`) |
```

Rules:

- Include file + line for code findings (e.g., `Card.tsx:42`).
- If the scan is clean, return `No findings — grid/touch-target scan clean` rather than silence.
- Never invent computed styles. If it needs devtools/rendering to confirm, say so.
