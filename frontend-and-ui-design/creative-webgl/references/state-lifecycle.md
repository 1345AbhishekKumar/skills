# State Management, Lifecycle & What's Next

## State management: keep re-render-triggering state out of the render loop

React's `useState`/`useReducer` are fine for things that should trigger a re-render — UI toggles,
loading states, which panel is open. They are the wrong tool for anything read or written every
frame (scroll progress, mouse position, a shared clock) — using `useState` there causes unnecessary
re-renders and, worse, can cause a `ShaderMaterial`'s uniforms object to be recreated, forcing a
shader recompile mid-animation.

- **Local, per-component, mutated every frame:** `useRef`. A ref persists across renders without
  triggering one — the correct home for a mesh reference, a clock instance, or a per-component
  animation-state object.
- **Shared across components, still per-frame:** a lightweight external store like Zustand. It
  provides a subscribable global store without React's re-render machinery in the hot path — good
  for things like global scroll progress or a shared time uniform multiple components need to read.
  Components subscribe only to the slice of state they need, avoiding the "everything re-renders
  when anything changes" problem a naive context-based approach would have.
- **Global UI state that should trigger re-renders:** normal React state/context is fine — this
  isn't the hot path.

## Resource disposal — the #1 cause of memory leaks in long-lived WebGL apps

Geometries, materials, and textures are allocated in GPU memory. JS garbage collection does not
know about that memory — a component unmounting in React does not automatically free the GPU
resources it created. Left unhandled, this shows up as "the page gets progressively slower/laggier
the longer it's open," which is a symptom of GPU memory pressure, not a JS performance issue.

**The rule:** whenever you create a geometry, material, or texture, dispose of it when it's no
longer needed.

```jsx
useEffect(() => {
  const geometry = new THREE.BoxGeometry();
  const material = new THREE.MeshStandardMaterial();
  // ... use them
  return () => {
    geometry.dispose();
    material.dispose();
  };
}, []);
```

In R3F, JSX-declared geometries/materials (`<boxGeometry />`) are disposed automatically when the
component unmounts — this is one of R3F's genuine conveniences. The cases that still need manual
disposal: anything created imperatively with `new THREE.X()` inside a `useEffect`/`useMemo` (loaded
textures, procedurally generated geometry, custom `ShaderMaterial` instances built outside JSX), and
anything reused/cached across components (dispose it explicitly when truly done, not per-component-unmount).

## WebGL context loss and recovery

The GPU context can be lost — driver crash, OS reclaiming resources under memory pressure, mobile
backgrounding. When it happens, every existing WebGL resource (compiled shaders, uploaded textures,
geometry buffers) becomes invalid simultaneously.

A production-grade scene should:
1. Listen for `webglcontextlost` on the canvas and call `event.preventDefault()` (without this, the
   context won't be restorable) and pause the render loop.
2. Listen for `webglcontextrestored` and re-initialize everything — shaders recompiled, textures
   re-uploaded, geometry re-created.

This matters most for anything expected to stay open a long time (dashboards, long scroll pages,
apps rather than single hero sections) or targeting lower-end/mobile hardware where context loss is
more common. For a short-lived hero section demo, it's reasonable to skip this and accept the rare
failure mode — mention the tradeoff if scoping down for that reason.

## WebGL → WebGPU: the practical migration story

WebGPU is the successor technology — explicit pipelines and command buffers instead of WebGL's
implicit state machine, plus first-class compute shaders (see `references/particle-systems.md`).
It offers better performance ceilings and more predictable behavior, but the ecosystem, docs, and
community troubleshooting resources are meaningfully less mature than WebGL's.

The practical adoption path today: Three.js's `WebGPURenderer` can automatically fall back to
WebGL 2 for browsers that don't support WebGPU, so a project can start using WebGPU-specific
features (like compute shaders for particles) without cutting off users on older browsers. Default
recommendation: stay on standard Three.js/`WebGLRenderer` unless the project specifically needs a
WebGPU-only capability (compute shaders at scale) or the user explicitly asks to target it — the
smaller ecosystem means more time spent debugging with less prior art to lean on.
