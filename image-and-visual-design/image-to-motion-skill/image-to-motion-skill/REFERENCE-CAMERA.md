# REFERENCE-CAMERA.md — disclosed reference

Load when you need full camera moves, depth techniques, and phrasing.

## Camera Moves — definition + when to use + failure

**Slow push-in / dolly forward:** camera moves forward into scene. Use for intimacy, tension, reveal. Failure: floaty if no parallax described. Pair with "parallax layers separate, foreground moves faster."

**Pull-back / dolly out:** camera retreats, reveals context. Use for establishing scale.

**Pan (slow drift left/right):** horizontal sweep. Minimalist branch: "subtle 5-degree drift" not aggressive pan.

**Tilt up/down:** vertical pivot. Reveal height or skyline.

**Tracking / lateral dolly:** follows subject side-to-side. Requires subject action verb.

**Drone ascend / crane up:** starts tight on detail, reveals vast environment. Epic scale.

**Dolly zoom:** background warps while subject stays. Tense, anxious mood.

**Whip pan:** fast blur to snap focus. Viral energy, transition.

**Handheld shake:** subtle grit. Cinematic noir. Specify "gentle handheld for realism" not "shaky."

**Static + subject motion:** camera locked, only subject moves. Best for product + Motion Brush isolation.

## Depth Techniques

- **Multi-layer parallax:** explicitly name 3 layers in prompt: "red poppy foreground, field midground, city background at golden hour"
- **Shallow depth of field:** "bokeh lights, shallow focus on subject" keeps temporal stability higher
- **Motion Brush phrasing (Runway):** "animate only steam rising from cup, rest static"

## Director Mode phrasing (Runway)
Use natural language: "Director Mode: slow push forward", "Director Mode: crane shot". Model responds best to one move at a time.

## Pika camera params
`zoom, pan, rotate, tilt` — single at a time. Combine via Pikaframes, not in one prompt.
