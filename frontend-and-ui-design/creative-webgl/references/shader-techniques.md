# Shader Techniques

GLSL is where the actual visual character of an effect gets made. This covers the recurring
patterns — you'll combine these, not use them in isolation.

## Uniforms are the interface between JS and the shader

A uniform is a value set from JS that stays constant across all vertices/fragments in one draw call.
Almost every dynamic shader effect boils down to: animate a uniform from JS (via GSAP, `useFrame`, or
a scroll listener), and use it inside the shader to drive color, position, or blending.

The two uniforms nearly every effect needs:
- `u_time` — accumulating elapsed time, for continuous ambient motion (`sin`/`cos`-driven pulsing,
  flowing gradients, oscillating distortion)
- `u_progress` (or similarly named 0→1 value) — for anything driven by a discrete event or scroll
  position, typically animated by GSAP/ScrollTrigger (see `references/r3f-gsap-scroll.md`)

## Vertex displacement (ripples, waves, organic deformation)

Move vertices by modifying `gl_Position` (or, in Three.js `ShaderMaterial`, the `position` attribute
before the built-in `projectionMatrix * modelViewMatrix` transform). A ripple centered on a point
(e.g. the mouse):

```glsl
uniform float u_time;
uniform vec2 u_mouse;
varying vec2 vUv;

void main() {
  vUv = uv;
  vec3 pos = position;
  float dist = distance(pos.xy, u_mouse);
  float wave = sin(dist * 8.0 - u_time * 3.0) * (1.0 / (dist + 1.0));
  pos.z += wave * 0.3;
  gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.0);
}
```
The `1.0 / (dist + 1.0)` term makes the wave fall off with distance from the source instead of
propagating at full strength forever — without it the effect looks uniform and flat rather than
originating from a point. Layer 2-3 sine waves at different frequencies/amplitudes for a more
organic, less mechanical result (a cheap approximation of fractal Brownian motion).

For genuinely organic motion (terrain, cloth, water that doesn't look like a pure sine wave), swap
the sine wave for a noise function — see `assets/glsl-snippets.glsl` for a ready-to-use simplex
noise implementation.

## Fragment shader transitions (crossfades, dissolves, displacement transitions)

**Simple crossfade** between two textures, driven by `u_progress`:
```glsl
uniform sampler2D u_texture1;
uniform sampler2D u_texture2;
uniform float u_progress;
varying vec2 vUv;

void main() {
  vec4 color1 = texture2D(u_texture1, vUv);
  vec4 color2 = texture2D(u_texture2, vUv);
  gl_FragColor = mix(color1, color2, smoothstep(0.0, 1.0, u_progress));
}
```
`smoothstep()` instead of raw `u_progress` gives an ease-in-out feel instead of linear blending —
use it any time a transition should feel natural rather than mechanical.

**Displacement/liquid transition** — instead of a flat crossfade, distort the UV coordinates of one
texture using a third noise/displacement texture (or the luminance of the other image) before
sampling, weighted by progress. This produces the "melting" or "swirling" transition look rather
than a plain dissolve. The core idea: `vec2 distortedUv = uv + noiseValue * u_progress * strength;`
then sample with `distortedUv` instead of `uv`.

**Dissolve/disintegration** — compare a per-pixel random or noise value against `u_progress`;
discard (or set alpha to 0) the fragment if the noise value is below progress:
```glsl
float n = noise(vUv * 40.0); // see assets/glsl-snippets.glsl
if (n < u_progress) discard;
```
This builds up a randomized "burning away" effect as progress increases, rather than a uniform fade.

## Noise for organic, non-repeating motion

Perlin/Simplex noise is the standard tool any time an effect needs to look organic rather than
mechanically periodic — clouds, fire, marble, water, glitch effects, "alive" distortion on an
otherwise static shape. Use `assets/glsl-snippets.glsl`'s `snoise()` (simplex noise) rather than
writing a noise function from scratch — it's a well-tested implementation and the source of most
subtle bugs in hand-rolled versions. Layer multiple octaves at different frequencies (fbm — fractal
Brownian motion, also in the snippets file) when a single noise call looks too smooth/uniform.

## Practical checklist when writing a new effect shader

1. What's the one uniform driving the effect — time, progress, or both?
2. Is the effect geometric (vertex shader) or purely visual/color (fragment shader), or both?
3. Does it need noise for organic feel, or is a pure math function (sine, smoothstep) enough?
4. Where does the uniform's value come from — `useFrame` (continuous), GSAP/ScrollTrigger
   (scroll/event-driven), or a raw event listener (mouse)? See `references/r3f-gsap-scroll.md`.
