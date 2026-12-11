# Report Template — SVG Forensic Report

Copy this structure for final report. Fill every section. No placeholders.

---

# SVG Forensic Report — {{filename}}

**Generated:** {{timestamp}}  
**Verdict:** {{BENIGN | SUSPICIOUS | MALICIOUS}} — Severity {{0-10}}/10  
**Safe to render:** {{YES | SANDBOXED | NO — SANITIZE FIRST}}  
**File size:** {{bytes}} | **Nodes:** {{count}} | **Depth:** {{max_depth}} | **ViewBox:** {{viewBox}}

## 1. Executive Summary
2-4 sentences: what the file is, what it does, final verdict and why.

## 2. IOCs (Indicators of Compromise)
Table:
| Type | Value | Location (line) | Risk |
| --- | --- | --- | --- |
| script | `<script>alert(1)</script>` | L12 | critical |
| external domain | https://evil.example | L45 href | high |

If none, state: No IOCs found.

## 3. Structural Dissection (dissect)
- Root attrs:
- Namespace list:
- Element counts table:
- Reference graph: use -> target, orphaned ids
- Visual fingerprint: width, height, layer breakdown

## 4. Threat Surface (surface)
Table per vector:
| Vector | Present | Count | Evidence (line:snippet) | Risk | Notes |
| --- | --- | --- | --- | --- | --- |
| script tag | yes/no |  |  |  |  |
| event handlers |  |  |  |  | list names found |
| javascript: URI |  |  |  |  |  |
| foreignObject |  |  |  |  |  |
| external href |  |  |  |  |  |
| data URI |  |  |  |  |  |
| entity expansion |  |  |  |  |  |

## 5. Concealment & Obfuscation (deobfuscate)
- Hidden elements: count and examples
- Encoding/obfuscation: types found
- Bloat indicators
- Comment analysis

## 6. Provenance (provenance)
- Creator tool:
- Comments/metadata:
- Embedded images:
- External domains footprint table: domain | count | sample lines

## 7. Complexity & Render Risk (render)
- Metrics table: size, nodes, path length, filters, anims, use expansion
- Bomb risk: yes/no with reason
- Optimization debt: unused defs, empty groups

## 8. Verdict & Recommendations (verdict)
- Verdict justification
- Remediation steps: sanitize actions (remove script, strip event attrs, inline external images, etc.)
- Minimal safe version suggestion

## Appendix — Raw Evidence Snippets
Include up to 20 most relevant raw snippets with line numbers.
