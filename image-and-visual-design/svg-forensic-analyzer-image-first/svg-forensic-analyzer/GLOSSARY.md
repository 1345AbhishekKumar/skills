# Glossary — SVG Forensic Analyzer

Disclosed reference for leading words.

## Predictability
Same process every run, not same output. Steps 1-7 always run in order, each judged by completion criterion.

## dissect
The action of building a full inventory — element counts, tree depth, reference graph. Use this word to anchor structural analysis. Recruits prior of lab dissection.

## surface
The action of exposing attack surface. Every script-capable pattern searched, present/absent recorded with evidence. Prior: attack surface analysis.

## deobfuscate
Reveal concealment, encoding, hidden render. Look for display:none, opacity 0, off-canvas, entities, base64. Prior: reverse engineering.

## provenance
Trace origin and creator. Extract metadata, comments, tool fingerprints, external domains. Prior: digital forensics provenance.

## render
Assess complexity and what happens if you render it. Metrics, bomb risk, filter cost. Prior: render pipeline risk.

## verdict
Single synthesized judgement: BENIGN / SUSPICIOUS / MALICIOUS, severity 0-10, safe-to-render. All prior findings collapse here.

## Completion Criterion
Checkable, exhaustive condition that tells agent a step is done. Format: Every X accounted for, or Every pattern searched with present/absent recorded.

## Legwork
The digging inside a step — parsing, searching raw, resolving hrefs. Driven by exhaustive criterion, not by rushing to next step.

## Premature Completion
Ending a step before genuinely done because post-completion steps are visible. Defense: sharpen criterion first, then hide later steps if needed. This skill prevents it by making each criterion require exhaustive evidence.

## Branch
Distinct invocation path: single file vs multiple files vs inline code block vs uploaded SVG. Every branch still runs Steps 1-7 per file.
