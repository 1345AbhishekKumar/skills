// r3f-scroll-shader-template.jsx
//
// Starter: a full-bleed shader plane whose `u_progress` uniform is driven by GSAP ScrollTrigger,
// with `u_time` kept running for ambient motion, and proper cleanup on unmount.
//
// Adapt the shader source and uniform set to the specific effect — this is the wiring, not the visual.
//
// Requires: three, @react-three/fiber, gsap (with ScrollTrigger registered once at app entry:
//   gsap.registerPlugin(ScrollTrigger))

import { useRef, useEffect } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

const vertexShader = /* glsl */ `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const fragmentShader = /* glsl */ `
  uniform float u_time;
  uniform float u_progress;
  varying vec2 vUv;

  void main() {
    // Replace with the real effect — this placeholder blends two colors by scroll progress
    // and adds a subtle time-based pulse so it's visibly alive even without scrolling.
    vec3 colorA = vec3(0.05, 0.05, 0.08);
    vec3 colorB = vec3(0.9, 0.5, 0.2);
    float pulse = sin(u_time * 2.0) * 0.05;
    vec3 color = mix(colorA, colorB, smoothstep(0.0, 1.0, u_progress + pulse));
    gl_FragColor = vec4(color, 1.0);
  }
`;

// materialRef is created by the parent and forwarded down, so the GSAP effect (which lives
// outside the Canvas) and the shaderMaterial JSX (which lives inside it) share the same
// uniforms object.
function ShaderPlane({ materialRef }) {
  // u_time keeps ticking every frame — independent of scroll, for ambient motion.
  useFrame((state) => {
    if (materialRef.current) {
      materialRef.current.uniforms.u_time.value = state.clock.elapsedTime;
    }
  });

  return (
    <mesh>
      <planeGeometry args={[2, 2, 32, 32]} />
      <shaderMaterial
        ref={materialRef}
        uniforms={{ u_time: { value: 0 }, u_progress: { value: 0 } }}
        vertexShader={vertexShader}
        fragmentShader={fragmentShader}
      />
    </mesh>
  );
}

export default function ScrollShaderSection() {
  const containerRef = useRef();
  const materialRef = useRef();

  useEffect(() => {
    const ctx = gsap.context(() => {
      gsap.to(materialRef.current.uniforms.u_progress, {
        value: 1,
        scrollTrigger: {
          trigger: containerRef.current,
          start: 'top top',
          end: 'bottom top',
          scrub: 1,       // ties progress to scroll with a slight smoothing lag
          pin: true,       // pins the section while the effect plays out; drop this if it shouldn't pin
          // markers: true, // uncomment while developing to see trigger start/end boundaries
        },
      });
    }, containerRef);

    return () => ctx.revert(); // tears down the GSAP timeline + ScrollTrigger instance on unmount
  }, []);

  return (
    <div ref={containerRef} style={{ height: '100vh', width: '100%' }}>
      <Canvas dpr={[1, 2]} camera={{ position: [0, 0, 1] }}>
        <ShaderPlane materialRef={materialRef} />
      </Canvas>
    </div>
  );
}
