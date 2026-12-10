// glsl-snippets.glsl
//
// Drop the functions you need into a shader's top-level scope (above main()). These are
// well-tested implementations — prefer them over hand-rolling noise from scratch, which is a
// common source of subtle visual bugs (banding, directional artifacts, discontinuities).

// ---------------------------------------------------------------------------
// 2D Simplex noise (Ashima Arts / Ian McEwan implementation — the standard one used across
// the WebGL community). Returns a value roughly in [-1, 1].
// ---------------------------------------------------------------------------
vec3 permute(vec3 x) { return mod(((x * 34.0) + 1.0) * x, 289.0); }

float snoise(vec2 v) {
  const vec4 C = vec4(0.211324865405187, 0.366025403784439,
                      -0.577350269189626, 0.024390243902439);
  vec2 i  = floor(v + dot(v, C.yy));
  vec2 x0 = v - i + dot(i, C.xx);
  vec2 i1 = (x0.x > x0.y) ? vec2(1.0, 0.0) : vec2(0.0, 1.0);
  vec4 x12 = x0.xyxy + C.xxzz;
  x12.xy -= i1;
  i = mod(i, 289.0);
  vec3 p = permute(permute(i.y + vec3(0.0, i1.y, 1.0)) + i.x + vec3(0.0, i1.x, 1.0));
  vec3 m = max(0.5 - vec3(dot(x0, x0), dot(x12.xy, x12.xy), dot(x12.zw, x12.zw)), 0.0);
  m = m * m;
  m = m * m;
  vec3 x = 2.0 * fract(p * C.www) - 1.0;
  vec3 h = abs(x) - 0.5;
  vec3 ox = floor(x + 0.5);
  vec3 a0 = x - ox;
  m *= 1.79284291400159 - 0.85373472095314 * (a0 * a0 + h * h);
  vec3 g;
  g.x = a0.x * x0.x + h.x * x0.y;
  g.yz = a0.yz * x12.xz + h.yz * x12.yw;
  return 130.0 * dot(m, g);
}

// ---------------------------------------------------------------------------
// Fractal Brownian Motion — layers several octaves of noise at increasing frequency and
// decreasing amplitude for a richer, less uniform result than a single noise() call.
// Use when a single snoise() looks too smooth/repetitive for the effect (terrain, clouds,
// organic surface distortion).
// ---------------------------------------------------------------------------
float fbm(vec2 p) {
  float value = 0.0;
  float amplitude = 0.5;
  float frequency = 1.0;
  for (int i = 0; i < 5; i++) {
    value += amplitude * snoise(p * frequency);
    frequency *= 2.0;
    amplitude *= 0.5;
  }
  return value;
}

// ---------------------------------------------------------------------------
// Smoothstep crossfade helper — for blending two values/colors with an eased curve instead
// of a linear mix(). Wraps GLSL's built-in smoothstep for readability at call sites.
// ---------------------------------------------------------------------------
float easedProgress(float progress) {
  return smoothstep(0.0, 1.0, progress);
}

// Example usage in a fragment shader:
//
//   uniform float u_time;
//   uniform float u_progress;
//   varying vec2 vUv;
//
//   void main() {
//     float n = fbm(vUv * 5.0 + u_time * 0.1);
//     vec3 color = mix(vec3(0.1), vec3(0.9, 0.6, 0.3), easedProgress(u_progress) + n * 0.1);
//     gl_FragColor = vec4(color, 1.0);
//   }
