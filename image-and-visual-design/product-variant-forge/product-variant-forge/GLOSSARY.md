# Glossary — Product Variant Forge

Disclosed reference for `SKILL.md`. Leading words only.

### anchor
The source product image + product type + immutable identity tokens. The contract: colorway, logo, material never drift across variants. Anchor is the single source of truth.

_Avoid_: reference image, source, original

### flex
The human action and attitude the user describes: "boy wearing and doing flexing and stunt", "model jumping", "casual walk". Flex drives pose, not identity.

_Avoid_: pose description, action prompt

### variant
A tight divergence — same anchor identity, different execution along one axis (camera, light, background, energy). Predictably different, not random.

_Avoid_: variation, version, option

### lock
Freezing a chosen variant's style DNA into 5 checkable tokens after user selection. After lock, DNA is immutable.

_Avoid_: chosen style, selected look

### propagate
Applying locked DNA to new product sides/angles while preserving anchor identity tokens relentlessly.

_Avoid_: apply style, transfer

### tight loop
A fast, deterministic, low-overhead rendering loop — 10 calls in parallel, no branching inside.

### DNA
The 5-token style lock: pose angle + lens/crop + lighting + background + energy.

### identity tokens
3-5 short tokens that define product truth, e.g., "white/red Air sole, black mesh upper, red swoosh side, gum outsole pattern"
