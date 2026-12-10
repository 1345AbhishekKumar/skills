# Performance & Architecture

The foundation everything else builds on. Get this wrong and no amount of shader polish saves the
experience — it'll just be a beautiful stutter.

## Frame-rate-independent timing

Animations tied directly to `requestAnimationFrame` call count run at different speeds on different
hardware: a 1-second animation at 60fps takes 2 seconds at 30fps. Always drive animation by elapsed
time (delta), not by frame count.

**Raw Three.js:**
```js
const clock = new THREE.Clock();

function animate() {
  requestAnimationFrame(animate);
  const delta = clock.getDelta(); // seconds since last call
  mesh.rotation.y += delta * rotationSpeed;
  renderer.render(scene, camera);
}
```
Call `clock.getDelta()` exactly once per frame — calling it a second time returns near-zero and
silently breaks the animation. `THREE.Clock` also handles the case where the browser tab was
backgrounded (which pauses rAF and would otherwise produce one huge erroneous delta on return)
better than a manual `Date.now()` diff.

For VR/AR contexts, use `renderer.setAnimationLoop()` instead of manual `requestAnimationFrame` —
it's required for those contexts to work correctly. For everything else, either is fine.

**R3F:** you get this for free — `useFrame((state, delta) => { ... })` hands you `delta` (seconds
since last frame) and `state.clock` already. Never instantiate your own `THREE.Clock` inside an R3F
component; `useFrame` is the source of truth.

## Draw calls are the real bottleneck

A draw call is a CPU→GPU handoff with real per-call overhead (state validation, driver communication).
Modern hardware can do thousands per second at 60fps, but scenes with many individual small objects
hit that ceiling fast — well before triangle count becomes the limiting factor. **Reduce draw call
count before you reduce polygon count.**

**Instancing — for many copies of the same geometry:**
```js
const geometry = new THREE.BoxGeometry(1, 1, 1);
const material = new THREE.MeshStandardMaterial();
const count = 5000;
const mesh = new THREE.InstancedMesh(geometry, material, count);

const dummy = new THREE.Object3D();
for (let i = 0; i < count; i++) {
  dummy.position.set(/* per-instance position */);
  dummy.updateMatrix();
  mesh.setMatrixAt(i, dummy.matrix);
}
mesh.instanceMatrix.needsUpdate = true;
```
This renders `count` objects in a single draw call. In R3F, `<instancedMesh>` wraps the same API —
use it any time you have more than ~50-100 copies of the same mesh (trees, stars, grid cells, UI
particles).

**Merging — for static geometry that never moves:**
Combine multiple meshes sharing a material into one `BufferGeometry` via
`BufferGeometryUtils.mergeGeometries()`. Good for fixed level geometry or scene dressing. If the
meshes have different geometries but a shared material, `THREE.BatchedMesh` handles that case
without requiring identical geometry.

**Texture atlases:** pack multiple small textures into one larger image and adjust UVs to sample
the right region, instead of binding a new texture per object (each bind has its own overhead, same
as draw calls). Worth doing when a scene has many small objects with different textures but could
otherwise share a material.

## GPU-centric architecture

The classic performance wall: a JS loop updates positions/colors for hundreds of objects every frame,
then uploads that data to the GPU — every single frame. This CPU→GPU transfer, repeated 60 times a
second, is expensive regardless of how tight the JS loop is.

The fix is to flip who does the work. Store the source data (positions, offsets, random seeds) in a
GPU buffer *once*, and let the vertex shader do the per-vertex math (applying a rotation, computing
a wave offset, reading `u_time`) directly on the GPU. The CPU's per-frame job shrinks to updating a
handful of uniforms — not thousands of matrices. This is the same principle behind
`references/particle-systems.md`'s Transform Feedback and compute shader approaches, just at a
smaller scale: whenever "loop over N objects and set values" appears in an `useFrame`/render loop
and N is more than a couple hundred, ask whether that loop can move into the shader instead.

## Responsive canvas & device pixel ratio

Two things every production scene needs:

**Resize handling** — listen for window resize, update both the renderer size and the camera aspect
ratio (forgetting the camera is a common bug that produces a stretched/squashed scene):
```js
window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});
```
In R3F, `<Canvas>` handles this automatically.

**Device pixel ratio (DPR)** — Retina/high-DPI screens have more physical pixels than CSS pixels.
Rendering at full native DPR looks sharp but can be a serious GPU load, especially on mobile where
DPR can be 3+. Clamp it:
```js
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
```
In R3F: `<Canvas dpr={[1, 2]}>`. This is a cheap, high-leverage optimization — always set it rather
than leaving it at the default.
