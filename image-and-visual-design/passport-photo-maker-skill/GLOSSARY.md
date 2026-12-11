# GLOSSARY.md — Passport Domain

Disclosed reference for this skill. Bold terms in SKILL.md are defined here.

**Compliant**
Image that passes every measurable spec for the target country: dimensions exact, head height in range, eye line in range, background uniform in target RGB, neutral expression, sRGB, 300-600 DPI, unaltered likeness.

**Biometric**
Measurements enabling automated face recognition: head height, eye line, yaw/pitch/roll. Yaw <=10°, Pitch <=10°, Roll <=5°.

**Head Ratio**
Chin-to-crown distance as percentage of frame height. Target 70-80% for all ICAO-based countries.

**Eye Line**
Vertical distance of eyes from bottom edge. US: 56-69% from bottom. UK/EU: bottom of eye socket 30-36mm from bottom.

**Tight Loop**
The crop-resize loop that must be fast, deterministic, low-overhead. One quality restated as single token: tight. Repeated to anchor execution.

**Plain Background**
No pattern, texture, gradient, shadow. Uniform RGB. US/India: RGB >=240. UK/EU: light grey/cream. Achieved by subject 0.5m from wall plus background replacement.

**Unaltered Likeness**
Keep natural skin texture, no filter, no smoothing, no reshaping, no AI beautification. Allowed: crop, resize, rotate, brightness/contrast, background replacement.

**Actual Size**
Print scaling = 100%, No Scaling, Borderless OFF. Using Fit-to-Page or Shrink-to-Fit distorts dimensions and violates compliance.

**Predictability**
Same compliant process every run, not same output. Skill must take same steps, same checks, same completion criteria.
