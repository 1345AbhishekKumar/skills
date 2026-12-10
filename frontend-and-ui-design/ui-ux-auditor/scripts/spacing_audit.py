#!/usr/bin/env python3
"""
spacing_audit.py

Scans a frontend codebase (CSS/SCSS/Tailwind/JSX/TSX) for:
  1. px spacing/sizing values that aren't multiples of 4 (violates 8pt/4pt grid)
  2. Tailwind arbitrary-value spacing/sizing (e.g. p-[13px], w-[43px]) — these
     bypass the design system's spacing scale by construction
  3. Interactive elements whose height/width (from inline style, JSX style
     objects, or Tailwind sizing classes) fall below common touch-target
     minimums (44px mobile, 24px WCAG 2.2 AA floor)

It also does a project-wide check for `prefers-reduced-motion` handling:
if the codebase contains animation code (CSS transitions/keyframes/animation,
or Framer Motion / GSAP usage) but no `prefers-reduced-motion` query anywhere,
that's flagged as a project-level Critical finding — treat it the same way
you'd treat a WCAG violation, since functionally it is one.

This is a heuristic scanner, not a full CSS engine — it doesn't resolve
computed styles, CSS variables, or cascade order. Treat every hit as a
candidate for manual review, not an automatic finding. It is meant to save
an auditor from manually grepping a whole codebase, not to replace judgment
about whether a given value is actually a problem (e.g., a deliberate 1px
hairline divider is not a spacing violation and is exempted below).

Exemptions (by design, to reduce noise):
  - 1px hairlines (borders, dividers) are exempt from the grid check.
  - `outline-*`, `border-*`, `font-*`, `line-height`, `letter-spacing`,
    `box-shadow`, `text-shadow`, `border-radius` are never treated as
    spacing-grid properties (substring matches like `height` inside
    `line-height` are explicitly excluded).
  - 2px `outline` focus rings (WCAG 2.2 Focus Appearance minimum) are
    not spacing violations and are never flagged.

Usage:
    python3 scripts/spacing_audit.py <path-to-project> [--ext .css,.scss,.tsx,.jsx] [--base 4] [--json]
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict

DEFAULT_EXTENSIONS = {".css", ".scss", ".less", ".tsx", ".jsx", ".ts", ".js", ".html"}

# CSS properties where spacing-grid rules apply. Matched as full property
# names only — the (?<![-\w]) lookbehind prevents substring false positives
# such as `height` inside `line-height` or `width`/`top` inside
# `border-width`/`border-top`.
SPACING_PROPS = r"(margin|padding|gap|top|left|right|bottom|width|height|row-gap|column-gap)"

# e.g. "margin-left: 13px;" or "padding: 8px 13px;"
CSS_PX_RE = re.compile(
    rf"(?<![-\w])(?P<prop>{SPACING_PROPS}(-\w+)?)\s*:\s*(?P<values>[^;{{}}]+)px",
    re.IGNORECASE,
)

# Grabs all px numbers within a matched value chunk (handles shorthand: "8px 13px 0 4px")
PX_NUM_RE = re.compile(r"(-?\d+(?:\.\d+)?)\s*px")

# Tailwind arbitrary value spacing/sizing utilities: p-[13px], gap-[22px], w-[43px], h-[7px], etc.
# Also covers size-*, space-x/y-*, inset-x/y-*, start-/end-*, basis-* which the
# old pattern missed. Deliberately excludes type/shape scales (text-, rounded-,
# leading-, tracking-) — those are type-system drift, not spacing-grid violations.
TW_ARBITRARY_RE = re.compile(
    r"\b(?:m|mt|mb|ml|mr|mx|my|p|pt|pb|pl|pr|px|py|gap|gap-x|gap-y|space-x|space-y|"
    r"w|h|size|min-w|min-h|max-w|max-h|top|left|right|bottom|inset|inset-x|inset-y|"
    r"start|end|basis)"
    r"-\[(-?\d+(?:\.\d+)?)(px|rem|em)?\]"
)

# Standard Tailwind spacing scale is 4px per step (1 = 0.25rem = 4px), so numeric
# Tailwind classes without brackets (p-3, gap-2, w-10) are already grid-safe and
# don't need scanning — only arbitrary bracket values escape the scale.

# Find interactive tags so we can inspect their sizing via style/class attributes.
INTERACTIVE_TAG_RE = re.compile(
    r"<(button|a|input)\b(?P<attrs>[^>]*)>",
    re.IGNORECASE,
)

# Double-quoted OR single-quoted HTML style attribute.
STYLE_ATTR_RE = re.compile(
    r"""style\s*=\s*(?:"(?P<dq>[^"]*)"|'(?P<sq>[^']*)')""",
    re.IGNORECASE,
)

# JSX style object: style={{ height: 20, width: '20px' }}
JSX_STYLE_OBJ_RE = re.compile(
    r"style\s*=\s*\{\{\s*(?P<body>[^}]*)\}\}",
    re.IGNORECASE,
)

# height/width declarations inside a style string/object.
STYLE_DIM_RE = re.compile(
    r"(?<![-\w])(height|width)\s*:\s*(-?\d+(?:\.\d+)?)\s*px",
    re.IGNORECASE,
)
JSX_DIM_RE = re.compile(
    r"(?<![-\w])(height|width)\s*:\s*['\"]?(-?\d+(?:\.\d+)?)(px)?['\"]?",
    re.IGNORECASE,
)

# class / className attribute (HTML + JSX).
CLASS_ATTR_RE = re.compile(
    r"""class(?:Name)?\s*=\s*(?:"(?P<dq>[^"]*)"|'(?P<sq>[^']*)'|\{\s*["`](?P<jsx>[^"`]*)["`])""",
    re.IGNORECASE,
)

# Tailwind sizing classes with explicit px: h-[20px], w-[20px].
TW_SIZED_ARBITRARY_RE = re.compile(
    r"\b(?:w|h|size|min-w|min-h|max-w|max-h)-\[(-?\d+(?:\.\d+)?)px\]",
    re.IGNORECASE,
)
# Tailwind numeric spacing scale: h-5 = 5*4 = 20px. Only applies to
# spacing-scale utilities (not w-1/2 fractions — excluded via lookahead).
TW_SIZED_NUMERIC_RE = re.compile(
    r"\b(?:h|w|size|min-w|min-h|max-w|max-h)-(\d+(?:\.\d+)?)(?![/\]])",
    re.IGNORECASE,
)

# Signals that animation code exists at all, so a missing reduced-motion
# query is worth flagging (no point flagging it on a fully static site).
# Covers CSS `animation:` (previously missed), framer-motion <motion.*>,
# AnimatePresence, useSpring, and motion/react imports.
ANIMATION_SIGNAL_RE = re.compile(
    r"(@keyframes|\banimation\s*:|\btransition\s*:|animate\(|"
    r"framer-motion|motion/react|<motion\.|AnimatePresence|"
    r"gsap|Animated\.|useAnimation|useSpring|useInView)",
    re.IGNORECASE,
)

REDUCED_MOTION_RE = re.compile(r"prefers-reduced-motion", re.IGNORECASE)

# Comment patterns stripped before the reduced-motion check so a
# "TODO: add prefers-reduced-motion" comment doesn't count as handling.
BLOCK_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
LINE_COMMENT_RE = re.compile(r"(?m)^\s*(//|#|<!--).*?$")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)


def is_grid_safe(value: float, base: int = 4) -> bool:
    return abs(value) % base == 0


def strip_comments_for_motion_check(text: str) -> str:
    text = HTML_COMMENT_RE.sub("", text)
    text = BLOCK_COMMENT_RE.sub("", text)
    # Only strip // comments outside of URLs (naive but effective: require
    # line to start with optional whitespace + //).
    text = LINE_COMMENT_RE.sub("", text)
    return text


def iter_interactive_sizes(tag_attrs: str):
    """Yield candidate (source, px_value) sizes from one tag's attributes."""
    # 1. HTML style="height:20px" (double or single quoted).
    m = STYLE_ATTR_RE.search(tag_attrs)
    if m:
        style_text = m.group("dq") if m.group("dq") is not None else m.group("sq")
        for dim in STYLE_DIM_RE.finditer(style_text or ""):
            yield ("inline-style", float(dim.group(2)))

    # 2. JSX style={{ height: 20 }} / style={{ height: '20px' }}.
    m = JSX_STYLE_OBJ_RE.search(tag_attrs)
    if m:
        for dim in JSX_DIM_RE.finditer(m.group("body") or ""):
            # JSX bare numbers are px by convention in React.
            yield ("jsx-style", float(dim.group(2)))

    # 3. Tailwind sizing classes.
    m = CLASS_ATTR_RE.search(tag_attrs)
    if m:
        class_text = m.group("dq") or m.group("sq") or m.group("jsx") or ""
        for arb in TW_SIZED_ARBITRARY_RE.finditer(class_text):
            yield ("tailwind-class", float(arb.group(1)))
        for num in TW_SIZED_NUMERIC_RE.finditer(class_text):
            try:
                yield ("tailwind-class", float(num.group(1)) * 4)
            except ValueError:
                continue


def scan_text(path, text, base=4):
    findings = []
    lines = text.splitlines()

    # 1. Plain CSS px values on spacing/sizing properties
    for match in CSS_PX_RE.finditer(text):
        prop = match.group("prop")
        values_chunk = match.group("values") + "px"
        for num_match in PX_NUM_RE.finditer(values_chunk):
            val = float(num_match.group(1))
            if val == 0:
                continue
            if abs(val) == 1:
                continue  # 1px hairline divider/border — exempt by design
            if not is_grid_safe(val, base):
                # Attribute multi-value declarations to the correct line by
                # offsetting to the number's position, not the prop start.
                abs_pos = match.start("values") + num_match.start()
                line_no = text[:abs_pos].count("\n") + 1
                findings.append(
                    {
                        "line": line_no,
                        "type": "off-grid-px",
                        "detail": f"{prop}: {val:g}px is not a multiple of {base}",
                        "snippet": lines[line_no - 1].strip() if 1 <= line_no <= len(lines) else "",
                    }
                )

    # 2. Tailwind arbitrary spacing/sizing values
    for match in TW_ARBITRARY_RE.finditer(text):
        raw = match.group(0)
        val_str = match.group(1)
        line_no = text[: match.start()].count("\n") + 1
        try:
            val = float(val_str)
        except ValueError:
            continue
        findings.append(
            {
                "line": line_no,
                "type": "tailwind-arbitrary",
                "detail": f"Arbitrary value '{raw}' bypasses the Tailwind spacing scale"
                + ("" if is_grid_safe(val, base) else f" and is not a multiple of {base} ({val:g})"),
                "snippet": lines[line_no - 1].strip() if 1 <= line_no <= len(lines) else "",
            }
        )

    # 3. Interactive elements with small explicit sizing
    for match in INTERACTIVE_TAG_RE.finditer(text):
        attrs = match.group("attrs") or ""
        line_no = text[: match.start()].count("\n") + 1
        for source, val in iter_interactive_sizes(attrs):
            if val < 24:
                severity = "Critical (below WCAG 2.2 AA 24px floor)"
            elif val < 44:
                severity = "Major (below 44px mobile touch-target recommendation)"
            else:
                continue
            findings.append(
                {
                    "line": line_no,
                    "type": "touch-target",
                    "detail": f"Interactive element sized {val:g}px via {source} - {severity}",
                    "snippet": lines[line_no - 1].strip() if 1 <= line_no <= len(lines) else "",
                }
            )
            break  # one finding per element is enough

    return findings


def main():
    parser = argparse.ArgumentParser(description="Audit a codebase for spacing/sizing grid and touch-target issues.")
    parser.add_argument("path", help="Path to project root or a single file")
    parser.add_argument(
        "--ext",
        default=",".join(sorted(DEFAULT_EXTENSIONS)),
        help="Comma-separated list of extensions to scan (default covers css/scss/less/tsx/jsx/ts/js/html)",
    )
    parser.add_argument(
        "--ignore",
        default="node_modules,.next,dist,build,.git,coverage,.turbo,out,storybook-static",
        help="Comma-separated directory names to skip",
    )
    parser.add_argument(
        "--base",
        type=int,
        default=4,
        choices=(4, 8),
        help="Grid base: 4 allows 4px half-steps (default), 8 enforces strict 8pt grid",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON instead of human-readable text",
    )
    args = parser.parse_args()

    extensions = {e.lower() if e.startswith(".") else f".{e.lower()}" for e in args.ext.split(",")}
    ignore_dirs = {d.strip() for d in args.ignore.split(",") if d.strip()}

    target = args.path
    files_to_scan = []

    if os.path.isfile(target):
        files_to_scan = [target]
    elif os.path.isdir(target):
        for root, dirs, files in os.walk(target):
            dirs[:] = [d for d in dirs if d not in ignore_dirs]
            for fname in files:
                if os.path.splitext(fname)[1].lower() in extensions:
                    files_to_scan.append(os.path.join(root, fname))
    else:
        print(f"Path not found: {target}", file=sys.stderr)
        sys.exit(1)

    all_findings = defaultdict(list)
    total = 0
    has_animation_code = False
    has_reduced_motion = False

    base_dir = target if os.path.isdir(target) else (os.path.dirname(target) or ".")

    for fpath in files_to_scan:
        try:
            with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except OSError:
            continue

        # Single read per file: reuse content for findings + motion signals.
        findings = scan_text(fpath, content, base=args.base)
        if findings:
            all_findings[fpath] = findings
            total += len(findings)

        if ANIMATION_SIGNAL_RE.search(content):
            has_animation_code = True
        if REDUCED_MOTION_RE.search(strip_comments_for_motion_check(content)):
            has_reduced_motion = True

    motion_finding = has_animation_code and not has_reduced_motion

    if args.json:
        payload = {
            "total": total,
            "files": len(all_findings),
            "motion_finding": (
                {
                    "severity": "Critical",
                    "detail": "animation code detected but no `prefers-reduced-motion` handling found",
                }
                if motion_finding
                else None
            ),
            "findings": [
                {"file": fpath, "issues": issues} for fpath, issues in sorted(all_findings.items())
            ],
        }
        print(json.dumps(payload, indent=2))
        return

    if motion_finding:
        print(
            "PROJECT-LEVEL FINDING [Critical]: animation code detected "
            "(keyframes/animation/transitions/Framer Motion/GSAP) but no `prefers-reduced-motion` "
            "handling found anywhere in the scanned files. Treat as an accessibility "
            "violation, not a style nitpick.\n"
        )

    if total == 0:
        if not motion_finding:
            print("No grid/touch-target issues detected by the scanner.")
            print("(This checks numeric violations only - still do a manual pass for anything the regex can't see.)")
        return

    print(f"Found {total} candidate issue(s) across {len(all_findings)} file(s):\n")
    for fpath, findings in sorted(all_findings.items()):
        rel = os.path.relpath(fpath, base_dir)
        print(f"## {rel}")
        for f in findings:
            print(f"  L{f['line']} [{f['type']}] {f['detail']}")
            if f["snippet"]:
                print(f"      {f['snippet']}")
        print()


if __name__ == "__main__":
    main()
