# Animation Principles for Awwwards

Animation bridges Design and Creativity. It must be purposeful, performant, and accessible. This reference guides the motion language of an award-level site, drawn from patterns observed across Site of the Day winners.

## The Prime Directive: Purposeful Motion

Every animation, transition, and micro-interaction must do one of three things:
1. **Provide feedback** – confirm an action (button press, form submit).
2. **Direct attention** – guide the eye to new or important content.
3. **Advance the narrative** – move the story forward in scroll-driven storytelling.

If an animation serves none of these, it's decoration. Decoration adds visual noise, burns performance budget, and weakens the user's sense of control. Cut it.

## Scroll-Driven Storytelling

The defining technique of modern Awwwards winners. The user's scroll position controls the timeline of an animation sequence.

- **GSAP + ScrollTrigger** is the standard. Use `scrub: true` to tie animation progress directly to scroll position – no lag, no surprise jumps.
- **Plan scenes, then animate.** Map the story beats (0%, 25%, 50%, 75%, 100% of scroll) *before* writing a single tween. Each beat defines what the user sees and what action occurs.
- **Pin sections** where deeper storytelling occurs. A pinned section stops scrolling to let an animation play out (e.g., product exploded view, stat counter).
- **Ease intentionally.** While scrubbed animations are linear by nature, scene transitions can use small ease curves. Avoid bouncy easings that divorce motion from the user's scroll velocity.

*Inspiration sources*: Scroll-driven storytelling description; GSAP as the choreography tool.

## Component-Level Animation

For UI micro-interactions (hover states, modals, layout shifts), use **Motion (Framer Motion)**. It's lightweight and declarative.

- **Hover**: gentle scale (1.02–1.05) or color shift. Instant reaction, no delay.
- **Entrance/exit**: fade + slight vertical shift (10–20px). Keep under 300ms.
- **Layout animations**: use `layout` prop for smooth reordering. Animate only `transform` and `opacity` to stay compositor-only (no layout/paint triggers).

## Performance Constraints

A janky animation destroys the premium feel and can tank INP (Interaction to Next Paint).

- **60fps target** – Every animation must hit 60fps on mid-range devices. Profile with Chrome DevTools Frame Rendering Stats.
- **Compositor-only properties** – Animate `transform` and `opacity`. Avoid animating `width`, `height`, `top`, `left`, `margin`, or `padding` – these trigger layout recalculations.
- **`will-change` sparingly** – Apply to elements that *will* animate, but remove it after animation ends. Overuse consumes GPU memory.
- **Long tasks <50ms** – Break up complex animation setups with `requestAnimationFrame` or split across frames. If a scroll-triggered animation causes a >50ms task, the user feels the delay.
- **3D scenes** – Use Three.js with LOD (level of detail) and occlusion culling. Profile GPU memory. Heavy 3D that runs on idle burns battery and can cause thermal throttling on mobile.

*Inspiration sources*: "Performance optimization" explicit requirements; CWV importance; 60fps and long tasks guidance.

## Accessibility and Reduced Motion

Not everyone can experience motion the same way.

- **`prefers-reduced-motion`** – Detect the user's OS setting. If `reduce`, replace complex animations with simple opacity fades (or disable non-essential motion entirely). This is a WCAG 2.2 requirement and a usability gate.
- **No flashing content** – No element may flash more than 3 times per second. This triggers seizures.
- **Scroll hijacking caution** – If scroll-driven storytelling overrides normal scroll behavior, provide an escape (a "skip animation" link or normal scroll fallback). Keyboard users must still be able to navigate.

*Inspiration sources*: Accessibility requirement for `prefers-reduced-motion`; seizure safety.

## Common Pitfalls from Award Losers

- **Custom cursors** that replace default – they often trap focus, hurt performance, and confuse screen readers. If used, they must be simple (GSAP follower) and not interfere with native cursor events or keyboard navigation. Many winners use *no* custom cursor.
- **Over-animating** – Every element flies in. The result is a chaotic mess with no hierarchy. Animate only the hero elements that carry the story.
- **Heavy hero videos** – Autoplay a compressed, short loop as a background. Use a static `poster` image as a fallback. A video that delays LCP beyond 2.5s is an automatic Usability fail.
- **Forgetting mobile** – Scroll-driven pinning and complex SVG morphs that work on desktop can choke mobile CPUs. Test on a real mid-range phone, not just emulator.

*Inspiration sources*: Custom cursor caveats; performance warnings; responsive testing necessity.

## Integration

In Step 3 (Build), implement animations with these principles. In Step 4 (Audit), verify 60fps, reduced motion fallback, and no long tasks. In Step 5 (Polish), do the final animation performance pass.