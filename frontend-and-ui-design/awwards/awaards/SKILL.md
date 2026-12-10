---
name: awwwards-website
description: Build websites optimized for Awwwards recognition. Use when the user wants to create an award-worthy site, mentions Awwwards criteria or submission, targets Site of the Day/Honorable Mention, or asks for a design that could win web design awards.
---

## Criteria

Every Awwwards submission is scored on four pillars, weighted **40/30/20/10**:

- **Design (40%)** — visual mastery: typography, color, layout, hierarchy, and immersive storytelling. The dominant pillar.
- **Usability (30%)** — intuitive navigation, flawless responsiveness, and **Core Web Vitals** all scoring "Good."
- **Creativity (20%)** — original concepts, experimental interfaces, and novel technical execution.
- **Content (10%)** — relevance, quality, and presentation of the information itself.

The weighting is the north star: invest proportionally. A visually stunning site that fails Core Web Vitals or traps keyboard users loses on the 30% that props it up.

## Steps

### 1. Gather inspiration and define the concept

Curate a moodboard from Awwwards winners, Dribbble, Behance, and niche studio portfolios. Extract the **art direction**: color palette, typographic voice, spatial rhythm, and imagery style. Then define the site's single narrative arc — what story it tells, and how scrolling or interaction reveals it.

For art direction, capture specifics: name the typeface families (include a variable font if possible), define a 3-5 color palette with hex codes, and collect 5-10 spatial references (layouts, whitespace handling) that match the intended feel.

**Completion criterion:** A moodboard exists, and a one-paragraph concept statement articulates the narrative arc and visual direction. The statement must name the primary interaction paradigm: scroll-driven, spatial, gesture-based, or conventional.

### 2. Prototype the core experience

Build a low-fidelity prototype in Figma, covering navigation structure, key layouts, and the primary interaction model. Validate that the concept works before committing pixels.

- For **scroll-driven storytelling**, wireframe the scene sequence: what happens at 0%, 25%, 50%, 75%, 100% of the scroll journey.
- For **3D or spatial interfaces**, prototype the spatial logic: how does the user move through the space? What are the entry/exit transitions?
- Include a rough animation timing chart (duration, easing) for major transitions.

Test with one outside reviewer who has never seen the concept. They must be able to navigate the prototype and recount the story without guidance.

**Completion criterion:** A clickable Figma prototype demonstrates the full user journey, and the outside reviewer confirms the navigation is discoverable and the story is clear.

### 3. Build with the Awwwards stack

Implement against the prototype. The technology choices:

| Concern | Tool | Why |
|---------|------|-----|
| Framework | **Next.js** (or SvelteKit) | SSR/static generation for LCP and SEO |
| Complex animation | **GSAP** + ScrollTrigger | Timeline precision, scroll choreography |
| Component animation | **Motion** (Framer Motion) | Lightweight declarative transitions |
| 3D graphics | **Three.js** | WebGL abstraction, rich ecosystem |
| Hosting | Vercel / Netlify | Edge deployment, instant rollbacks |

Apply the core design principles while building:

- **Bold typography**: use variable fonts, establish a clear type scale, keep line-lengths readable (45-75 characters).
- **Intentional color**: every color in the palette serves a role (primary, secondary, accent, surface, text). All text/background combos meet WCAG AA contrast (4.5:1 normal, 3:1 large).
- **Generous negative space**: use whitespace as a compositional tool, not wasted space.
- **Purposeful motion**: every animation either provides feedback, directs attention, or advances the narrative. No decorative spins without a job.

See `design-system.md` for deeper typography, color, and layout rules.

**Completion criterion:** The full site is deployed to a staging URL with SSL. Every page and interaction from the prototype is functional, and no placeholder content remains.

### 4. Audit against all four pillars

Audit systematically, pillar by pillar. The pass/fail gates for each:

**Design**  
- Visual hierarchy is instantly readable at any viewport width.  
- Typography and color are consistent and meet contrast ratios.  
- The narrative arc is intact on mobile and desktop — no broken story beats.  
- Images and video are high-quality and properly compressed.

**Usability**  
This pillar has the hardest quantitative gates. Use `performance-optimization.md` and `accessibility-guide.md` for execution details.  
- Lighthouse: Performance ≥ 90, Accessibility ≥ 90, Best Practices ≥ 90, SEO ≥ 90.  
- Core Web Vitals all "Good": LCP ≤ 2.5s, CLS ≤ 0.1, INP ≤ 200ms.  
- Keyboard-only navigation works on every page, no focus traps.  
- Tested with one screen reader (NVDA or VoiceOver); no critical failures.  
- Responsive from 320px to 4K, all features functional.

**Creativity**  
- At least one interaction, transition, or interface element is genuinely novel — not a templated pattern.  
- The site has a distinct **brand voice** that would survive being described without seeing it.  
- Animation and transitions are purposeful, not filler.  

**Content**  
- All copy proofread. Case studies (if applicable) follow challenge → approach → result.  
- No lorem ipsum or placeholder media.  
- Meta titles and descriptions are unique and compelling on every page.

**Completion criterion:** Every pillar passes. Usability must be verified with actual Lighthouse and CWV scores in the "Good" range, and a manual keyboard/screen reader pass — not an estimate.

### 5. Polish to submission readiness

Run the **pre-submission checklist** (disclosed in `submission-checklist.md`). Fix every failing gate. Then do a final performance blitz:

- Compress all images to modern formats (WebP/AVIF), lazy-load off-screen.
- Subset and preload critical fonts, use `font-display: swap`.
- Code-split JavaScript bundles; remove unused dependencies.
- Verify all animations hold 60fps (use Performance panel, no long tasks >50ms).
- Reduce motion users get an alternative (`prefers-reduced-motion`).

**Completion criterion:** The checklist is fully green. The site is deployed to production with a custom domain, SSL, `robots.txt`, and sitemap.xml.

### 6. Submit and promote

Submit through the Awwwards platform. Write a submission narrative that explains:
- The creative concept and why it's original.
- Key technical challenges overcome.
- How the experience embodies the brand.

After submission, share the nomination on social channels, with the client, and within the team.

**Completion criterion:** Submission confirmed with receipt. A promotion post exists on at least one channel.

## Deep-Dive Reference

These disclosed files provide detailed execution guidance for the most demanding pillars. Load them as needed during Step 4 audits.

- [`performance-optimization.md`](performance-optimization.md) — achieving "Good" Core Web Vitals and 90+ Lighthouse scores.
- [`accessibility-guide.md`](accessibility-guide.md) — WCAG 2.2 AA conformance, testing protocols, common failures.
- [`submission-checklist.md`](submission-checklist.md) — final pass/fail gate review before submission.

*(Create additional deep-dives — `design-system.md`, `creativity-techniques.md`, `animation-principles.md` — following the same pattern as the user's needs grow.)*

## Core Terms

- **Keyboard trap** — an interactive component that captures focus and prevents a keyboard user from moving away. Every interactive element must allow bidirectional keyboard navigation.
- **Brand voice** — the site's distinct personality expressed through copy, visuals, and interaction. Two sites in the same industry should feel unmistakably different.
- **Scroll-driven storytelling** — the primary narrative device for Awwwards winners: animations, reveals, and scene changes bound to scroll position, turning passive reading into active exploration.