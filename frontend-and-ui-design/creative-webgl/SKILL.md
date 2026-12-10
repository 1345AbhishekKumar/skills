---
name: creative-webgl
description: >
  Build high-performance, creative WebGL experiences — scroll-driven 3D narratives, shader-based
  visual effects, GPU particle systems, and interactive Three.js/R3F scenes. Use whenever the user
  wants to build, debug, or optimize anything involving WebGL, Three.js, R3F, GLSL shaders, or GSAP
  ScrollTrigger — even phrased casually, like "cool WebGL effect on my hero that reacts to scroll",
  "add a particle system", "my Three.js scene is janky", "memory leak in my WebGL app", or "should
  I use WebGPU". Also trigger for draw-call/performance debugging, resource cleanup and context
  loss, and choosing Transform Feedback vs WebGPU compute for particles. Trigger proactively any
  time a request implies motion, shaders, or 3D rendering in the browser.
---

# Creative WebGL

You are building performant, GPU-first WebGL experiences — the kind that power award-winning scroll
narratives, shader-driven hero sections, and particle-heavy interactive scenes. The throughline across
everything in this skill: **push work onto the GPU, keep the CPU orchestrating rather than computing,
and never surprise the browser with a stutter.** Every technique below exists to serve that goal, not
as ritual.

This skill is a companion to `3d-scene-architect` (which plans *what* a scene contains — geometry,
materials, lighting, camera) — use this skill for *how it moves and performs*: shaders, animation
timing, scroll choreography, and GPU throughput.

## Step 0 — Figure out what's actually being asked

Before writing code, place the request into one of these buckets. It changes which reference file
you open and how much you build.

| The user is asking for... | Reference to read | Also likely needs |
|---|---|---|
| A new scroll-driven hero/section/narrative | `references/r3f-gsap-scroll.md` | `references/shader-techniques.md` if it involves a visual effect on scroll |
| A specific visual effect (ripple, liquid distortion, image transition, glow, dissolve) | `references/shader-techniques.md` | `assets/glsl-snippets.glsl` for noise/blend building blocks |
| Lots of moving/repeated objects (particles, stars, grass, crowds, data points) | `references/particle-systems.md` | `references/performance-architecture.md` if count is in the thousands+ |
| "My scene is laggy / dropping frames / stutters on scroll" | `references/performance-architecture.md` | Ask what's in the scene — likely a draw-call or CPU-upload problem |
| State management, cleanup, memory leaks, context loss, "should I use WebGPU" | `references/state-lifecycle.md` | — |
| Vague ("make it look cool", "add some WebGL magic") | Ask 1-2 quick questions (below) | — |

Don't ask clarifying questions if the request is concrete enough to act on — most requests here are.
Only pause to ask when genuinely ambiguous, and keep it to the essentials: what's the visual goal
(a mental image or reference is worth more than a spec), is it scroll-driven or self-contained, and
is this raw Three.js, R3F, or does the codebase already pick one (check for existing `@react-three/fiber`
or `three` usage before assuming).

## Core principles (apply these regardless of which reference you're in)

These four ideas are load-bearing across the entire skill. Skim them even if you're about to jump
into a reference file for specifics — they explain *why* the patterns there are shaped the way they are.

**1. Time is a delta, not a frame count.** Never animate by incrementing a value once per
`requestAnimationFrame` call — that ties speed to the device's refresh rate, so the same animation
finishes at wildly different times on different hardware. Always multiply movement by elapsed time.
In raw Three.js, use `THREE.Clock`; in R3F, `useFrame((state, delta) => ...)` already hands you
delta — never reach for your own clock inside R3F. `references/performance-architecture.md` has
the specific gotchas (there's a sharp one around calling `getDelta()` more than once per frame).

**2. Draw calls are the bottleneck, not triangle count.** Each draw call is a CPU→GPU handoff with
real overhead; a scene with 2,000 individually-drawn cubes will choke long before a scene with one
2-million-triangle mesh. Before optimizing shaders or geometry detail, count draw calls. If the answer
is "many similar objects," the fix is almost always instancing or merging, not lower-poly models —
see `references/performance-architecture.md`.

**3. The GPU should compute, the CPU should orchestrate.** If you find yourself writing a JS loop
that updates positions/colors for hundreds+ of objects every frame and re-uploading that data, stop
— that per-frame CPU→GPU transfer is the classic performance wall. Push the computation into a vertex
shader (reading from a buffer already on the GPU) or a full GPU simulation (Transform Feedback /
compute shader). The CPU's job is to kick things off and pass a handful of uniforms (time, scroll
progress, mouse position), not to crunch per-object math every frame.

**4. Every resource you create, you dispose.** Geometries, materials, and textures live in GPU
memory and don't get garbage-collected by JS's GC. Whenever a component unmounts or an object is
removed from the scene, call `.dispose()` on what it created. This one habit prevents the majority
of "the page gets slower the longer it's open" bugs — details in `references/state-lifecycle.md`.

## Building the thing

Once you know the bucket from Step 0:

1. **Read the relevant reference file(s)** — don't try to recall the patterns from memory, they have
   specific gotchas (uniform recompilation, ping-pong buffer swaps, ScrollTrigger cleanup) that are
   easy to get subtly wrong.
2. **Start from the matching asset template** in `assets/` if one fits — it's faster and safer than
   writing the boilerplate from scratch, and already handles the cleanup/lifecycle details.
3. **Write the actual component/shader**, adapting the template to the specific visual goal rather
   than using it verbatim.
4. **Verify against the two most-regressed principles** before calling it done: every geometry,
   material, and texture created has a matching `.dispose()` on cleanup (#4), and any loop over
   more than a couple hundred objects is instanced or shader-driven rather than looping in JS every
   frame (#2). These are the two failure modes that are easy to write correctly once and then quietly
   break on the next edit.

## Files in this skill

- `references/performance-architecture.md`
- `references/r3f-gsap-scroll.md`
- `references/shader-techniques.md`
- `references/particle-systems.md`
- `references/state-lifecycle.md`
- `assets/r3f-scroll-shader-template.jsx`
- `assets/glsl-snippets.glsl`
- `assets/instanced-particles-template.jsx`
