# Advanced Shader & Effect Techniques

Disclosed reference for `webgl-performant`. Contains shader code snippets, GPU particle details, and creative application patterns.

## Shader Patterns

### 1. Animated Uniform Crossfade
Blend two textures with a progress uniform.

```glsl
uniform sampler2D tex1;
uniform sampler2D tex2;
uniform float uProgress;

varying vec2 vUv;

void main() {
  vec4 color1 = texture2D(tex1, vUv);
  vec4 color2 = texture2D(tex2, vUv);
  float t = smoothstep(0.0, 1.0, uProgress);
  gl_FragColor = mix(color1, color2, t);
}
```

Update `uProgress` via GSAP ScrollTrigger `onUpdate`.

### 2. Vertex Wave Displacement
Ripple a plane based on distance from mouse.

```glsl
uniform vec2 uMouse;
uniform float uTime;

varying vec2 vUv;
attribute vec3 position;

void main() {
  vec3 pos = position;
  float dist = length(pos.xy - uMouse.xy);
  float wave = sin(dist * 10.0 - uTime * 5.0) * (1.0 / (dist + 0.2));
  pos.z += wave * 0.5;
  gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.0);
}
```

### 3. Procedural Noise (Simplex 2D)
Use the [webgl-noise](https://github.com/ashima/webgl-noise) library, or inline a compact function:

```glsl
// Minimal Simplex noise (for fragment shaders)
float snoise(vec2 v) { /* implementation */ }
// Animate with time
float n = snoise(vUv * 2.0 + uTime * 0.1);
gl_FragColor = vec4(vec3(n), 1.0);
```

## GPU Particle Systems

### WebGL 2 Transform Feedback Pattern
1. Create two `BufferGeometry` instances with the same particle attributes (position, velocity, etc.).
2. Compile a vertex shader that reads old attributes, updates them, and writes to varyings.
3. Set `transformFeedback` on the material.
4. In the loop:
   - Bind input buffer, run simulation pass (render to transform feedback target).
   - Swap buffers.
   - Use updated buffer as input to a regular point‑sprite render.

Libraries like `three-vfx` wrap this complexity.

### WebGPU Compute Shader Pattern
- Create a `GPUBuffer` for particle data (positions, velocities).
- Write a WGSL compute shader that updates the buffer.
- Each workgroup thread handles one particle.
- In the frame: dispatch compute pass, then render with the buffer as vertex input.

## Creative Application Patterns

### Interactive Gallery
- Display each image as a texture on a plane in a 3D space.
- Use GSAP ScrollTrigger to animate a uniform that controls a reveal (e.g., blur → sharp, fade in, displacement).
- Mouse position can drive a subtle parallax effect via a shader uniform.

### Generative Art
- Pure fragment shader with time and noise.
- Combine multiple noise octaves (fractal Brownian motion) for organic shapes.
- Expose parameters (color palette, speed) as uniforms and let the user adjust via UI.

### Product Configurator
- Load a 3D model, allow rotation with mouse/touch.
- Use a custom shader that blends between a solid texture and a glowing wireframe (based on a `uWireframe` uniform).
- Wireframe effect: check `gl_FragCoord` against edges using `fwidth()` or compute barycentric coordinates.