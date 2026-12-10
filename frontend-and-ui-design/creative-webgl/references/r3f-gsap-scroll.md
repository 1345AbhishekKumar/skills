# React Three Fiber + GSAP + Scroll-Driven Animation

This combination — R3F for declarative scene structure, GSAP's ScrollTrigger for choreography — is
the standard stack behind most scroll-driven WebGL narratives (product reveals, cinematic brand
stories, portfolio scroll-throughs).

## The division of labor

Keep these three concerns separate — it's what makes the codebase maintainable:

- **R3F components** define scene structure (what meshes exist, their materials, hierarchy)
- **`useFrame`** handles continuous per-frame updates local to a component
- **GSAP + ScrollTrigger** handles scroll-position-driven choreography and timeline sequencing,
  living outside the render loop

Don't try to make GSAP drive `useFrame`-style continuous animation, and don't try to make `useFrame`
compute scroll-linked sequencing — each tool is better at its own job.

## `useFrame` basics

```jsx
function SpinningMesh() {
  const meshRef = useRef();
  useFrame((state, delta) => {
    meshRef.current.rotation.y += delta * 0.5; // radians/sec, frame-rate independent
  });
  return <mesh ref={meshRef}><boxGeometry /><meshStandardMaterial /></mesh>;
}
```
`useFrame` callbacks run every frame for as long as the component is mounted — R3F handles
starting/stopping it via the component lifecycle, so you don't need to manage that yourself.

**Don't use `useState` for anything read inside `useFrame` or passed to a shader every frame.**
`useState` triggers a re-render (and can even cause `ShaderMaterial` to recompile), which is exactly
the overhead you're trying to avoid in a render loop. Use `useRef` for anything mutable that changes
every frame but doesn't need to trigger UI updates — scroll progress, mouse position, a shared
uniforms object.

## Driving a shader uniform from GSAP + ScrollTrigger

This is the core pattern for scroll-driven shader effects: GSAP animates a uniform value on a
timeline tied to scroll position; the shader reads that uniform to drive the visual.

```jsx
function ScrollShaderPlane() {
  const materialRef = useRef();
  const containerRef = useRef();

  useEffect(() => {
    const ctx = gsap.context(() => {
      gsap.to(materialRef.current.uniforms.u_progress, {
        value: 1,
        scrollTrigger: {
          trigger: containerRef.current,
          start: 'top top',
          end: 'bottom top',
          scrub: 1,       // ties progress directly to scroll, with 1s of smoothing lag
          pin: true,       // optional: pins the element while the effect plays out
        },
      });
    }, containerRef);

    return () => ctx.revert(); // cleans up GSAP + ScrollTrigger instances on unmount
  }, []);

  return (
    <div ref={containerRef}>
      <Canvas>
        <mesh>
          <planeGeometry args={[2, 2, 64, 64]} />
          <shaderMaterial
            ref={materialRef}
            uniforms={{ u_progress: { value: 0 }, u_time: { value: 0 } }}
            vertexShader={vertexShader}
            fragmentShader={fragmentShader}
          />
        </mesh>
      </Canvas>
    </div>
  );
}
```

Key details that are easy to get wrong:

- **Always use `gsap.context()` + `ctx.revert()` in cleanup.** Without it, ScrollTrigger instances
  from unmounted components keep listening to scroll and can fire on stale refs — a common source
  of "it worked once then broke" bugs in React.
- **`scrub`** ties the timeline directly to scroll position rather than playing once when triggered.
  `scrub: true` is 1:1 with scroll; `scrub: 1` adds a small lag (in seconds) for a smoother feel —
  usually the better choice for anything visual.
- **Uniforms are mutated in place**, not replaced — `gsap.to(uniforms.u_progress, { value: 1, ... })`
  animates the `.value` property GSAP finds on that object. Don't try to animate `materialRef.current`
  directly.
- If `u_time` needs to keep animating independent of scroll (ambient motion under a scroll-driven
  effect), update it in a `useFrame` alongside the ScrollTrigger-driven `u_progress` — they can
  coexist on the same material.

## ScrollTrigger capabilities worth knowing

- **Pinning** (`pin: true`) — freezes an element in place while the rest of the page scrolls past
  it, for the duration of the trigger. The staple of "scroll through a 3D object" sections.
- **Scrubbing** (`scrub`) — see above; makes the animation directly scrollable rather than
  play-once.
- **Start/end positions** — precise control over when a trigger activates relative to any element
  (`start: 'top center'`, etc.), not just the trigger element itself.
- **Callbacks** (`onEnter`, `onLeave`, `onUpdate`) — fire logic at specific points in the scroll
  progress, useful for toggling non-animated state (e.g., swapping DOM content) in sync with the
  3D scene.

## Smooth scroll with Lenis

Native browser scroll can feel abrupt next to a carefully-timed ScrollTrigger sequence. Lenis
provides physics-based smooth scrolling that pairs well with ScrollTrigger:

```jsx
useEffect(() => {
  const lenis = new Lenis();
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add((time) => lenis.raf(time * 1000));
  gsap.ticker.lagSmoothing(0);
  return () => lenis.destroy();
}, []);
```
The `lenis.on('scroll', ScrollTrigger.update)` line is essential — without it, ScrollTrigger doesn't
know Lenis moved the scroll position and its triggers won't fire correctly.

## Passing scroll/time data into shaders without re-renders

Prefer plain refs or a lightweight external store (Zustand — see `references/state-lifecycle.md`)
over React state for anything read every frame. A `useRef` holding `{ scrollProgress, mouseX, mouseY }`
that gets mutated by event listeners and read inside `useFrame` avoids the re-render cost entirely.
