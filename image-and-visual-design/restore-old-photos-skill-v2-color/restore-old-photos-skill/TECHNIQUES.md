# Techniques — restore-old-photos

External reference. Loaded only when its branch fires. Keeps SKILL.md legible.

## clean plate rules — only needed when scratch/tear/crease/dust tags exist
- Work at full resolution, non-destructive layer.
- Use inpainting guided by surrounding texture, not generative fill that invents objects.
- For scratches: line detection + content-aware fill along gradient.
- For tears: expand mask 2px, fill from both sides, keep edge grain.
- Done when visual inspection at 100% shows no repeat pattern.

## true tone rules — only needed when fading or color-cast tags exist
- Sample paper white from border, not from face, to set neutral.
- Restore contrast with curves, not auto-levels that clip.
- Fix faded colors by recovering per-channel density, preserve original film look.
- Skin check: check true tone on faces against natural range.
- Branch: B&W photo — skip saturation, only restore luminance and contrast.

## face lock rules — only needed when faces detected
- Detect all faces first, assign ID.
- Restore with identity-preserving model (e.g. GFPGAN/CodeFormer at low fidelity weight).
- Keep original pores and wrinkles, remove only damage.
- Compare embedding distance before/after — reject if identity drifts.

## color pop rules — only needed when user asks for modern look / colorize
- Triggered by leading word color pop.
- Apply only after clean plate + true tone done — never colorize a dirty plate.
- Use realistic colorization: natural skin, period-accurate clothing (vest dark navy, shirts muted blue/off-white), brick reddish-brown, wood weathered, shoes brown leather.
- Keep saturation low-natural, no neon.
- Preserve face lock: identity check after color.
- Done when color pop shows believable modern colors with no color bleed and no oversaturation.

## Export rules — every branch
- Keep original untouched.
- Save restored as high-res PNG/JPG, same aspect ratio.
- Include B&W restored + colorized if color pop was requested.
- Include change list: "Scratch TL -> removed", "Fading -> true tone corrected", "Color pop -> natural color added".
- Ask user if they want colorize for B&W only if not already done — now optional branch, not mandatory.

## Implementation hints
- Python: OpenCV inpaint, Pillow, GFPGAN for faces.
- Steps are relentless legwork: scan whole image at 100%, not thumbnail.
- Progressive disclosure: only load clean plate section if Step 1 found scratches/tears.
