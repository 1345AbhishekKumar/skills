# Performance Optimization for Awwwards

Achieving "Good" Core Web Vitals and a 90+ Lighthouse Performance score is non-negotiable for the Usability pillar. This guide provides the specific optimization strategies and audit process.

## Target Metrics

| Metric | "Good" Threshold |
|--------|------------------|
| LCP (Largest Contentful Paint) | ≤ 2.5 seconds |
| CLS (Cumulative Layout Shift) | ≤ 0.1 |
| INP (Interaction to Next Paint) | ≤ 200 milliseconds |
| Lighthouse Performance | ≥ 90 (mobile & desktop) |

## Strategy by Metric

### LCP – Fastest Meaningful Paint

LCP measures when the largest content element (hero image, heading, video poster) becomes visible. Optimize the critical rendering path.

1. **Reduce server response time.** Use SSR/static generation (Next.js) with CDN caching. Edge functions on Vercel/Netlify serve from close to the user.
2. **Eliminate render-blocking resources.** Inline critical CSS for above-the-fold, defer non-critical CSS/JS. Use `<link rel="preload">` for the LCP image/font.
3. **Optimize the LCP element itself.**
   - Serve images in modern formats (WebP/AVIF) with responsive `srcset`.
   - Preload the LCP image: `<link rel="preload" as="image" href="hero.webp">`.
   - Avoid lazy-loading the LCP element – it must load immediately.
   - For text-based LCP, subset and self-host the font; use `font-display: swap` and preload the woff2.
4. **Minify and compress everything.** Brotli compression for text assets. Tree-shake JavaScript.

### CLS – Zero Visual Surprises

CLS measures unexpected layout shifts. Reserve space for all dynamic content.

1. **Set explicit width/height on every `<img>`, `<video>`, and ad slot.** The browser can allocate the box before the asset loads.
2. **Never insert content above existing content.** This includes banner injections, chat widgets, or dynamic DOM inserts. Use CSS transforms for animations that don't affect layout.
3. **Use `font-display: optional` or `swap` with proper fallback size matching.** Ensure fallback fonts share similar metrics to avoid text reflow.
4. **Lazy-load below-fold images with a known aspect-ratio container.**

### INP – Responsive Interactions

INP measures the latency of user interactions (clicks, taps, key presses). It replaces First Input Delay (FID). Keep the main thread free.

1. **Break up long tasks.** A single JavaScript task should never exceed 50ms. Use `setTimeout` or `requestIdleCallback` to yield to the browser.
2. **Debounce scroll and resize handlers.** GSAP's ScrollTrigger is already performant, but custom scroll handlers must be throttled.
3. **Avoid layout thrashing.** Batch style reads and writes. Use `will-change` sparingly and only on elements that will animate.
4. **Move heavy work off the main thread.** Web Workers for data processing, WebGL for 3D (which runs on GPU).
5. **Code-split and lazy-load non-critical JavaScript.** Use dynamic `import()` for below-fold components.

## Audit Process (do every sprint)

1. Run **Lighthouse** in Chrome DevTools (Incognito, Simulated Fast 3G/4x CPU slowdown). Record Performance, Accessibility, Best Practices, SEO scores.
2. Run **PageSpeed Insights** for field data (if available) and lab data. Target 90+ on mobile.
3. Use the **Performance panel** to profile interactions: record a user flow, check for long tasks and layout shifts.
4. Validate CWV in **Chrome User Experience Report** (CrUX) or **Web Vitals extension**.
5. For animation fluidity, inspect the **Frame Rendering Stats** in DevTools – ensure 60fps with no dropped frames during scroll-driven sequences.

## Common Pitfalls

- Heavy WebGL/Three.js scenes without LOD (level of detail) or occlusion culling. Profile GPU memory.
- Custom cursors that trigger `mousemove` repaints. Keep them simple; use `will-change: transform` and `position: fixed`.
- Third-party scripts (analytics, chat) that delay the `load` event. Load them async with a low priority or after idle.
- Large video autoplay as a hero background. Compress video to <1MB, use `poster`, and consider Lottie or canvas as lighter alternatives.

Fallback: if a specific interaction is causing INP > 200ms, redesign it to be less heavy. No visual flourish is worth a failed CWV.