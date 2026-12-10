# Accessibility Guide for Awwwards

WCAG 2.2 Level AA conformance is expected. An inaccessible site fails the Usability pillar and is morally a no-go. Automated tools only catch ~30% of issues; manual testing is required.

## Core Principles

1. **Perceivable** – Users can perceive all content (text alternatives, captions, adaptable).
2. **Operable** – Interface works with keyboard and other input methods, no seizure triggers.
3. **Understandable** – Content is readable and predictable.
4. **Robust** – Content works with current and future assistive technologies.

## High-Priority Checklist (by component)

### All Pages
- [ ] Semantic HTML landmarks: `<header>`, `<main>`, `<nav>`, `<footer>` used.
- [ ] Page has a descriptive `<title>` and a `<h1>` that matches.
- [ ] Language attribute set: `<html lang="en">`.
- [ ] Sufficient color contrast: 4.5:1 for normal text, 3:1 for large text (18px+ bold or 24px+), 3:1 for UI components and graphical objects.

### Keyboard Navigation
- [ ] All interactive elements focusable and reachable via `Tab`.
- [ ] Focus order follows a logical sequence (usually DOM order).
- [ ] Visible focus indicator on all interactive elements (do not rely on browser default, but if custom, provide an obvious outline/ring).
- [ ] No **keyboard traps** – anywhere.
- [ ] Skip-to-content link at the top of the page (visible on focus).
- [ ] Custom dropdowns, modals, and carousels manage focus correctly: open modal moves focus inside, close returns focus to trigger.

### Images & Media
- [ ] All meaningful images have descriptive `alt` text. Decorative images use `alt=""` (null).
- [ ] Videos have captions and, if informative audio, transcripts.
- [ ] Audio does not autoplay for more than 3 seconds (or provide a pause/stop control).

### Forms
- [ ] Every input has an associated `<label>` (explicit or implicit).
- [ ] Error messages are descriptive and programmatically linked (`aria-describedby`).
- [ ] Required fields indicated visually and with `required` attribute.

### Motion & Animation
- [ ] No content flashes more than 3 times per second.
- [ ] `prefers-reduced-motion` media query implemented: if `reduce`, disable non-essential animations or replace with simple fades.
- [ ] Scroll-driven animations respect reduced motion; do not enforce parallax if user requests reduction.

### WCAG 2.2 Specifics
- [ ] Focus Appearance (2.4.11): focus indicator meets minimum area and contrast requirements.
- [ ] Dragging Movements (2.5.7): any function that requires dragging also accessible via single-pointer clicks.
- [ ] Target Size (2.5.8): pointer target size at least 24x24 CSS pixels (except inline links).
- [ ] Consistent Help (3.2.6): help mechanisms (contact, FAQ) located in same relative order across pages.

## Testing Protocol

### Automated (baseline)
- Run Lighthouse Accessibility audit. Aim for 100, fix any issue not a false positive.
- Use axe DevTools browser extension for deeper scans.

### Manual (necessary)
1. **Keyboard test:** Unplug your mouse. Tab through every page. Verify you can reach and activate every control, and that focus never disappears into a trap.  
2. **Screen reader test:** Use NVDA (Windows) or VoiceOver (Mac). Navigate the full site. Listen for:  
   - All content announced in a logical order.  
   - Images announced with meaningful alt text; decorative images ignored.  
   - Dynamic content changes (modals, form errors) announced via live regions (`aria-live`).  
3. **Zoom test:** Zoom browser to 200%. Verify no content overlaps or becomes hidden; horizontal scroll avoided unless necessary.  
4. **Contrast audit:** Use a contrast checker (e.g., WebAIM) on every text/background combination. Do not rely solely on the automated score—it may miss gradient or image backgrounds.

### Remediation Prioritization
- Critical: keyboard traps, missing form labels, missing alt text on content images, contrast below 3:1.  
- High: focus indicator absent, dynamic content not announced, videos without captions.  
- Medium: target size, consistent navigation.

Remember: accessibility is not a final checkbox. It is part of every design and development decision. Build it in from the first wireframe.