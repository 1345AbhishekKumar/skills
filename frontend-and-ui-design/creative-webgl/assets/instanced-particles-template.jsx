// instanced-particles-template.jsx
//
// Starter for the common particle case: hundreds to low-thousands of simple particles (drifting
// dust, stars, floating shapes) rendered as a single draw call via InstancedMesh. Motion is
// computed per-instance inside useFrame using stored per-instance data — no shader simulation
// needed at this scale.
//
// For tens of thousands+ or particles needing persistent evolving state, see
// references/particle-systems.md for the Transform Feedback / WebGPU compute approach instead.
//
// Requires: three, @react-three/fiber

import { useRef, useMemo } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';

export default function InstancedParticles({ count = 500 }) {
  const meshRef = useRef();
  const dummy = useMemo(() => new THREE.Object3D(), []);

  // Per-instance data generated once, not every frame — each particle gets a random starting
  // position, a drift speed, and a phase offset so they don't all move in lockstep.
  const particles = useMemo(() => {
    return Array.from({ length: count }, () => ({
      position: new THREE.Vector3(
        (Math.random() - 0.5) * 10,
        (Math.random() - 0.5) * 10,
        (Math.random() - 0.5) * 10
      ),
      speed: 0.2 + Math.random() * 0.5,
      phase: Math.random() * Math.PI * 2,
      scale: 0.05 + Math.random() * 0.1,
    }));
  }, [count]);

  useFrame((state) => {
    const t = state.clock.elapsedTime;
    particles.forEach((particle, i) => {
      // Cheap, per-particle motion — fine at this count since it's plain JS math, not a GPU upload
      // of full vertex data. If this scales up to tens of thousands, move this math into a vertex
      // shader instead (see references/performance-architecture.md's GPU-centric section).
      const y = particle.position.y + Math.sin(t * particle.speed + particle.phase) * 0.5;

      dummy.position.set(particle.position.x, y, particle.position.z);
      dummy.scale.setScalar(particle.scale);
      dummy.updateMatrix();
      meshRef.current.setMatrixAt(i, dummy.matrix);
    });
    meshRef.current.instanceMatrix.needsUpdate = true;
  });

  return (
    <instancedMesh ref={meshRef} args={[null, null, count]}>
      <sphereGeometry args={[1, 8, 8]} />
      <meshStandardMaterial color="#ffffff" emissive="#ffffff" emissiveIntensity={0.3} />
    </instancedMesh>
  );
}
