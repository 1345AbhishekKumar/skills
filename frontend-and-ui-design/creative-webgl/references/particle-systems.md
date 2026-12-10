# Particle Systems

The right technique depends entirely on scale. Don't reach for the heaviest tool by default.

## Match the technique to the count

| Particle count | Behavior | Technique |
|---|---|---|
| Up to a few hundred | Simple motion (drift, orbit, twinkle) | `InstancedMesh` with per-instance offsets, updated via `useFrame` or shader uniform — see `assets/instanced-particles-template.jsx` |
| Thousands–tens of thousands, simple shared physics | Uniform behavior (gravity, wind) computed identically per-particle | `InstancedMesh` + per-vertex math in the shader itself (positions computed from `u_time` + a stored per-instance seed, no CPU update loop) |
| Tens/hundreds of thousands+, particles need individual persistent state (velocity, lifetime) that evolves over time | Full simulation | WebGL 2 Transform Feedback (below) |
| Same as above, on a codebase already targeting WebGPU, or needing more general GPGPU (fluid, N-body) | Full simulation, more flexible | WebGPU compute shaders (below) |

The mistake to avoid: updating particle positions in a JS loop every frame and re-uploading the
buffer. That's the CPU→GPU transfer bottleneck described in `references/performance-architecture.md`
— it caps out in the hundreds/low-thousands range regardless of how tight the loop is. Anything
beyond that needs the computation to happen on the GPU, not just the rendering.

## WebGL 2: Transform Feedback

Transform Feedback captures a vertex shader's output and writes it into a GPU buffer, instead of
(or in addition to) rasterizing it. This lets a "simulation shader" run entirely GPU-side: read old
particle state, apply physics, write new state — no round-trip through JS.

**The ping-pong pattern:**
1. Create two identical buffers (A and B) holding particle state (position, velocity, lifetime).
2. Each frame: bind buffer A as input, run the simulation vertex shader with Transform Feedback
   active, capture the output into buffer B.
3. Render using buffer B's data (position/color) for a normal point-sprite or quad draw pass.
4. Swap A and B for the next frame — B (just written) becomes next frame's input.

This keeps the entire update+render loop on the GPU, which is what makes hundreds of thousands of
particles feasible in real time. It's genuinely fiddly to hand-roll (managing two VBOs, varyings,
and the swap correctly), so before implementing from scratch, check whether a library already wraps
it for the target framework (e.g. `three.quarks` or similar Three.js particle libraries) — reach
for raw Transform Feedback only when an existing library's API can't express the specific behavior
needed.

## WebGPU: Compute Shaders

WebGPU's compute shaders are the more modern, more flexible successor — they run independently of
the render pipeline rather than piggybacking on vertex shader output capture, which makes them
better suited to general GPGPU work (not just particles: fluid sims, N-body, image processing).

**The workflow:**
1. Create GPU buffer(s) holding particle data.
2. Write a compute shader in WGSL that reads a particle's state, updates it, writes it back.
3. Each frame, encode a compute pass that dispatches the shader across the particle count
   (one thread per particle, organized into workgroups).
4. Use the updated buffer as vertex data for a normal render pass.

Three.js's `WebGPURenderer` supports this and can fall back to WebGL 2 automatically for browsers
without WebGPU support, which is the practical way to adopt it today without cutting off users on
older browsers. Since the WebGPU ecosystem and its documentation are less mature than WebGL's,
expect more first-principles debugging and less Stack-Overflow-shaped help when going this route —
factor that into the decision, not just raw capability.

## Decision shortcut

If someone asks for "a particle effect" without specifics, default assumption: they mean the
`InstancedMesh` tier (hundreds, simple motion) unless they explicitly describe something that needs
persistent per-particle physics at massive scale (smoke/fire simulations, crowd simulations,
anything described as "hundreds of thousands"). Confirm the visual goal before jumping to Transform
Feedback or WebGPU — it's a lot of added complexity that's wasted if `InstancedMesh` would have
looked identical.
