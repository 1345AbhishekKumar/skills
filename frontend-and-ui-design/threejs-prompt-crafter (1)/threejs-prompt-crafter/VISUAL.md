# Visual taxonomy — disclosed reference for reference branch

## Lighting
- direction: read shadow — left / right / top / back
- soft: shadow blur large, penumbra wide
- hard: sharp shadow edge
- temperature: warm 3000K / neutral 5500K / cool 8000K

## Materials
- matte: roughness 0.8 to 1.0, metalness 0.0
- glossy: roughness 0.1 to 0.3, metalness 0.1 to 0.3
- metal: metalness 0.7 to 1.0, roughness 0.2 to 0.4
- glass/translucent: transmission 0.6 to 1.0, roughness 0.0 to 0.2

## Camera
- eye-level: y 1.6, z 5 to 8
- low: y 0.3, looking up
- top-down: y 10 to 15, rot x -90deg
- dutch: z rotation 10 to 20deg

## Depth
- fg: z 0 to 5
- mid: z 5 to 15
- bg: z 15 to 30 + fog

## Palette
Extract 3 hex, assign: hex1 = primary material, hex2 = fog / background, hex3 = light tint / UI accent

## How to use this file
This is disclosed reference. Agent loads it only when Step 1 detects reference branch. Keeps top of SKILL.md legible and avoids sprawl.
