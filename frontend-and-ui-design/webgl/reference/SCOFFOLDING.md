# Project Boilerplate & State Management

Disclosed reference for `webgl-performant`. Provides the initial file structure, hook patterns, and store setup.

## Directory Layout

```
src/
  components/
    Canvas.jsx          # R3F Canvas provider, global setup
    Experience.jsx      # Main 3D scene composition
    Models.jsx          # GLTF/GLB loading
    Shaders/
      CustomMaterial/   # Folder per shader material
        vert.glsl
        frag.glsl
  hooks/
    useUniforms.js      # Custom hook for shared shader uniforms
  store/
    useStore.js         # Zustand store
  utils/
    scrollTriggers.js   # GSAP + ScrollTrigger logic
    lenis.js            # Lenis instance
  App.jsx
  main.jsx
```

## Core Boilerplate

### 1. Lenis + GSAP Integration (`src/utils/lenis.js`)
```js
import Lenis from '@studio-freight/lenis'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

gsap.registerPlugin(ScrollTrigger)

const lenis = new Lenis({
  duration: 1.2,
  easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
})

function raf(time) {
  lenis.raf(time)
  ScrollTrigger.update()
  requestAnimationFrame(raf)
}

requestAnimationFrame(raf)
```

### 2. R3F Canvas (`src/components/Canvas.jsx`)
```jsx
import { Canvas } from '@react-three/fiber'
import { Experience } from './Experience'

export default function SceneCanvas() {
  return (
    <Canvas
      gl={{ antialias: false, powerPreference: "high-performance" }}
      dpr={[1, Math.min(window.devicePixelRatio, 2)]}
      camera={{ position: [0, 0, 5], fov: 45 }}
    >
      <Experience />
    </Canvas>
  )
}
```

### 3. Shared Uniforms via Hook (`src/hooks/useUniforms.js`)
```js
import { useRef, useMemo } from 'react'
import { useFrame } from '@react-three/fiber'

export function useUniforms() {
  const clockRef = useRef({ time: 0, delta: 0 })
  const scrollProgressRef = useRef(0)

  useFrame((state, delta) => {
    clockRef.current.time = state.clock.elapsedTime
    clockRef.current.delta = delta
  })

  const uniforms = useMemo(() => ({
    uTime: { value: 0 },
    uProgress: { value: 0 },
  }), [])

  useFrame(() => {
    uniforms.uTime.value = clockRef.current.time
    uniforms.uProgress.value = scrollProgressRef.current
  })

  return { uniforms, scrollProgressRef }
}
```

### 4. Zustand Store (`src/store/useStore.js`)
```js
import { create } from 'zustand'

export const useStore = create((set) => ({
  ready: false,
  setReady: (val) => set({ ready: val }),
  selectedModel: null,
  setSelectedModel: (model) => set({ selectedModel: model }),
}))
```

## Avoiding Shader Recompilation

- Create `shaderMaterial` **outside** the component, or memoize it with `useMemo` and an empty dependency array.
- Update uniforms via `useFrame` using refs, not by changing the material reference.
- Do **not** place a `shaderMaterial` inside `useState` that is updated on every frame.

## Cleanup Pattern

```jsx
useEffect(() => {
  const geometry = new THREE.PlaneGeometry()
  const material = new THREE.ShaderMaterial({ ... })
  const mesh = new THREE.Mesh(geometry, material)
  scene.add(mesh)
  return () => {
    scene.remove(mesh)
    geometry.dispose()
    material.dispose()
  }
}, [])
```