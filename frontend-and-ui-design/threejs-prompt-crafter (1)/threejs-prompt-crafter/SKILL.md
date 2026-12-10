---
name: threejs-prompt-crafter
description: threejs prompt forge — Use when user wants text-to-prompt for threejs scene, provides reference image for image-to-prompt threejs scene, wants to refine existing threejs prompt. Also when another skill needs threejs html prompt.
---

# Threejs Prompt Forge

Crafts a tight prompt that creates a single-file scene using html + threejs + tailwindcdn. Outputs prompt only.

Leading words: prompt, scene, scaffold, tight, reference.

## Steps

### Step 1: Detect branch
Check input to select branch.

- text branch: user gives only text description
- reference branch: user provides image
- refine branch: user provides existing prompt

Completion criterion: branch = text | reference | refine identified. If reference branch, image is loaded and viewable.

### Step 2: Extract scene
Do relentless legwork here. Do not jump to forging.

If text branch:
Capture scene type, camera behavior, lighting mood, 3-5 objects with material, one interaction.

If reference branch:
Analyze image and extract:
- composition and depth — foreground / mid / background
- camera angle — eye-level / top-down / low / dutch
- lighting — direction, soft vs hard, temperature, shadow cue
- materials — roughness / metalness / translucency cue
- palette — 3 dominant hex colors
- objects — 3-5 items with shape + material + placement
- mood — one word

If refine branch:
List what scaffold or visual anchors are missing.

Completion criterion: exhaustive scene spec written. For reference branch, every bullet filled from observation, not invention.

### Step 3: Forge tight prompt
Combine scaffold + scene + deliverable.

Completion criterion: final prompt contains scaffold block + scene block + deliverable block + for reference branch visual anchors. Prompt is copy-pasteable, a generator can build without asking.

## Reference — single source of truth

### Scaffold block
```
single file index.html, no npm, no build
tailwind via https://cdn.tailwindcss.com
three via importmap: "three": "https://unpkg.com/three@0.160.0/build/three.module.js" and "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/"
canvas #c w-screen h-screen, div #ui absolute top-4 left-4 z-10
renderer antialias + PCFSoft shadows, pixelRatio min(dpr,2)
camera Perspective 75 0.1 1000 + resize handler
OrbitControls from three/addons/controls/OrbitControls.js with damping
animate loop with clock.getDelta() + controls.update()
```

### Deliverable block
```
output single index.html that runs on open, responsive, shadows, tailwind overlay, commented sections init / lights / objects / loop
```

### Tight prompt templates

**Text branch output:**
```
Create a tight scaffold scene:

scaffold: [paste scaffold block]
scene: -. camera. lighting. objects [list with material]. interaction [event -> result]. performance 60fps mobile
deliverable: [paste deliverable block]
style: [low-poly / realistic / minimal], tight code[type][mood][behavior][setup]
```

**Reference branch output:**
```
Create a tight scaffold scene grounded in reference image:

scaffold: [paste scaffold block]

reference: image shows, camera, lighting [direction + temp + soft/hard + shadow], materials [rough/metal cues], palette [hex1 hex2 hex3], depth [fg/mid/bg], mood[composition][angle][word]

scene: translate reference into threejs -. keep palette and lighting direction from reference. objects [grounded list with placement]. interaction [event -> result][type]

deliverable: [paste deliverable block] + match visual mood of reference, not copy image pixels
```

### Progressive disclosure
For visual taxonomy mapping — roughness values, light rigs, camera presets — see VISUAL.md. Load only for reference branch.
