---
name: webgl-performant
description: Use when the user wants to create high-performance WebGL, Three.js, React Three Fiber, shader, particle, or scroll-driven 3D experiences — or needs GPU‑centric architecture, draw‑call minimisation, GSAP+ScrollTrigger integration, shader techniques, profiling, project scaffolding, state management, or WebGPU readiness.
---

# High-Performance WebGL

Build a production‑ready, GPU‑centric WebGL application — from foundational performance to scroll‑driven narrative, creative shaders, and GPU particle systems. This skill gives you the steps, reference tables, and disclosed deep dives.

## Steps

### 1. Foundational performance
Lock the rendering loop to elapsed time, not frame rate. Minimise draw calls through instancing and geometry merging. Offload vertex transforms to the GPU.

- **Timing:** Use `requestAnimationFrame` with a delta‑time (`dt`). Prefer `THREE.Clock` in Three.js — call `getDelta()` only once per frame.
- **Draw calls:** Identify repeated objects and convert to `InstancedMesh`. For static, same‑material geometry, merge into a single `BufferGeometry` or use `BatchedMesh`. Combine textures into a texture atlas where possible.
- **GPU‑centric:** Store per‑instance transforms in vertex attribute buffers; let the vertex shader apply them. No per‑frame CPU‑to‑GPU data uploads for moving particles or sprites.

**Completion:** The render loop uses a single clock; repeated geometry uses instancing or merging; vertex animations run on the GPU without per‑frame buffer uploads.

### 2. Architecture choice
Choose the stack that best fits the project's complexity and developer experience.

- **React Three Fiber (R3F) + GSAP + Lenis:** Declarative 3D, component‑scoped `useFrame` hooks, smooth scrolling. The standard for scroll‑driven narratives.
- **Raw Three.js + GSAP:** When React is not used. Manual render loop, direct control.

**Completion:** The chosen stack is documented and a basic canvas / scene renders without errors.

### 3. Project scaffolding
Set up a clean directory structure and boilerplate that ties the chosen libraries together. See `SCAFFOLDING.md` for the full template.

- **Structure:** `src/components/3D/`, `src/shaders/`, `src/utils/`.
- **R3F Canvas:** Wrap the app, configure renderer, camera, pixel ratio clamp.
- **GSAP + Lenis:** Instantiate a single Lenis instance and create GSAP timelines that use ScrollTrigger.
- **Shared refs:** A `useRef` for a shared clock and another for the global scroll progress (0–1). Avoid React state for these.

**Completion:** The boilerplate runs with no console errors; the shared refs are accessible across 3D components.

### 4. State management
Separate high‑frequency mutable values from reactive UI state to prevent shader recompilation and wasted renders.

- **Mutable values:** `useRef` for `uTime`, `uProgress`, scroll offset. Updated in `useFrame` or `ScrollTrigger.onUpdate`.
- **App state:** Zustand store for loading states, UI toggles, selected model. Keep it thin.
- **Shader safety:** Never instantiate a `shaderMaterial` inside a `useState` that triggers on animation frames; create materials outside the render loop and mutate uniforms via refs.

**Completion:** No shader program recompiles on state change; frame‑data refs are updated without causing React re‑renders.

### 5. Shader‑driven visuals
Create custom materials with GLSL. Animate uniforms via JavaScript, displace vertices, and process fragments. Deep examples in `TECHNIQUES.md`.

- **Uniform animation:** Expose uniforms (`uTime`, `uProgress`, `uMouse`) and update them in `useFrame` or a GSAP tween.
- **Vertex displacement:** Modify `gl_Position` with sine/cosine waves, noise, or scroll‑linked offsets.
- **Fragment effects:** Use `mix()` and `smoothstep()` for crossfades; apply procedural noise for distortions.

**Completion:** At least one custom shader material is active in the scene with an animated uniform driving a visible effect.

### 6. Scroll‑driven narrative
Make the scroll position the director of 3D animation. Use GSAP ScrollTrigger to drive shader uniforms and camera paths.

- **Pinning & scrubbing:** Pin a section and scrub a GSAP timeline — pass the progress (0‑to‑1) to a shader uniform `uProgress`.
- **Camera control:** Tween `camera.position` and `lookAt` along a path tied to scroll progress.
- **DOM sync:** Show/hide overlay text or UI at specific progress points using ScrollTrigger callbacks.
- **Multi‑section:** Each page section can have its own 3D scene or animation timeline.

**Completion:** Scrolling smoothly controls a visible shader effect or camera movement; pinned sections hold while 3D transitions complete.

### 7. Creative application patterns
Build immersive experiences: interactive galleries, generative art, product configurators. Apply the shader and scroll techniques above. Patterns detailed in `TECHNIQUES.md`.

- **Gallery:** Display images as textured planes in a 3D room; reveal with custom shader transitions on scroll or hover.
- **Generative art:** Use procedural noise (Perlin, Simplex, Worley) in fragment shaders to create evolving visuals.
- **Configurator:** Animate between solid and wireframe states using blended materials; let the user rotate the model.

**Completion:** The chosen creative pattern is implemented with at least one custom shader effect driven by user interaction or scroll.

### 8. Particle systems
Put 10k+ particles on the GPU. Choose the right technique for your target API. Reference details in `TECHNIQUES.md`.

- **WebGL 2 Instancing:** Use `InstancedMesh` with a per‑instance attribute for position/velocity. Update positions via a vertex shader reading a time uniform — no CPU upload.
- **WebGL 2 Transform Feedback:** For complex GPU simulation (physics, lifetime), set up a ping‑pong buffer with a simulation vertex shader that writes back to a buffer.
- **WebGPU Compute:** Use compute shaders to update particle buffers independently from the render pass.

**Completion:** A particle system of 10k+ particles runs at a stable 60fps, with simulation logic residing entirely on the GPU.

### 9. Profiling & debugging
Find and eliminate bottlenecks. Monitor draw calls, GPU memory, and frame time.

- **Draw call count:** Use the browser's performance panel or Spector.js; target < 100 calls per frame where possible.
- **GPU timing:** Check for long shader compilation and costly draw calls using the WebGL inspector.
- **Memory leaks:** After unmounting a component, verify that geometries, materials, and textures are `.dispose()`d.
- **Context loss:** Simulate via `WEBGL_lose_context` extension; ensure the app pauses on loss and restores resources on `webglcontextrestored`.

**Completion:** A profile run shows draw calls under the target, no frame drops from shader compilation, and memory is stable after repeated mount/unmount cycles.

### 10. Lifecycle & responsive hardening
Make the app resilient from launch to cleanup.

- **Responsive sizing:** On `resize`, update renderer size and camera aspect; clamp device pixel ratio to `Math.min(window.devicePixelRatio, 2)`.
- **Cleanup:** In React, the return of `useEffect` must call `.dispose()` on every Three.js object created in the effect.
- **Context recovery:** Register for `webglcontextlost` and `webglcontextrestored`; on restore, recompile shaders and reupload assets.
- **Production checklist:** Minify GLSL, compress textures, test on low‑end devices and mobile.

**Completion:** The app resizes correctly and looks sharp; no memory leaks after lifecycle cycling; context loss is handled without a white screen.

---

## Reference Tables

### Foundational Principles

| Principle | Technique | Rationale |
|-----------|-----------|-----------|
| **Frame‑rate independence** | Delta‑time via `THREE.Clock` / `requestAnimationFrame` | Consistent motion across devices |
| **Draw‑call minimisation** | Instancing, geometry merging, texture atlases | Single largest performance lever |
| **GPU‑centric** | Store transforms on GPU, vertex shader processing | Avoid CPU‑to‑GPU upload bottleneck |
| **Responsive rendering** | Clamp pixel ratio, dynamic resize | Sharp visuals without GPU overwork |

### Draw‑Call Reduction Techniques

| Technique | When to Use | Three.js Implementation |
|-----------|-------------|--------------------------|
| Instancing | Many identical objects (trees, particles) | `InstancedMesh` |
| Geometry merging | Static, same‑material meshes | Merge into single `BufferGeometry` |
| BatchedMesh | Different geometries, same material | `BatchedMesh` (newer versions) |
| Texture atlas | Multiple textures, shared material | Pack textures, adjust UVs |

### ScrollTrigger Quick Reference

| Feature | Purpose |
|---------|---------|
| `trigger` | Element that activates the animation |
| `start` / `end` | Scroll positions (`top center`, `+=500`) |
| `scrub` | Syncs timeline to scroll position |
| `pin` | Holds element in place during scroll |
| `onUpdate` | Callback to pipe progress into shaders |

For deeper examples and code, open the disclosed references:
- `TECHNIQUES.md` — shader code, particle system patterns, creative applications.
- `SCAFFOLDING.md` — project boilerplate, hooks, state management.