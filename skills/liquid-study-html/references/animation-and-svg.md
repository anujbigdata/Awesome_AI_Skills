# Smooth 60fps Animations & Inline SVG Diagram Guide

Synthesized from `skills-slides` (`animation-patterns.md`, `css-effects-cookbook.md`), `html-ppt-skill` (`animations.css`, `runtime.js`), `visual-explainer` (`diagrams.md`, `motion.md`), and Modern Web Guidance.

---

## 1. Performance & Accessibility Laws

1. **Compositor-Only Properties**: Animate **`transform`** (`translate3d`, `scale`, `rotate`) and **`opacity`** ONLY. Never animate `width`, `height`, `top`, `left`, or `backdrop-filter` blur radius on scroll!
2. **Ambient Orb Containment**: Keep blurred background orbs inside a `position: fixed; inset: 0; overflow: hidden; pointer-events: none; z-index: 0;` container and animate gently via slow GPU `transform: translate3d(...) scale(...)` loops (`16s–24s ease-in-out infinite`).
3. **Mandatory Reduced Motion**:
   ```css
   @media (prefers-reduced-motion: reduce) {
     *, *::before, *::after {
       animation-duration: 0.01ms !important;
       animation-iteration-count: 1 !important;
       transition-duration: 0.01ms !important;
       scroll-behavior: auto !important;
     }
     .lg-orb { animation: none !important; }
     [data-reveal] { opacity: 1 !important; transform: none !important; }
   }
   ```
   And in JS, guard interactive pointer effects with:
   `const prefersReduced = matchMedia('(prefers-reduced-motion: reduce)').matches;`

---

## 2. Core Animation Patterns

### A. Native Scroll Progress Bar (Modern CSS + Fallback)
```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: scroll()) {
    @keyframes lg-grow-progress {
      from { transform: scaleX(0); }
      to   { transform: scaleX(1); }
    }
    #scroll-progress {
      transform-origin: 0 50%;
      animation: lg-grow-progress auto linear;
      animation-timeline: scroll(root block);
    }
  }
}
```
Fallback in JS if `!CSS.supports('animation-timeline', 'scroll()')`:
```js
if (!CSS.supports('animation-timeline', 'scroll()')) {
  const bar = document.getElementById('scroll-progress');
  addEventListener('scroll', () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
  }, { passive: true });
}
```

### B. Smooth Staggered Card Entrances (`IntersectionObserver`)
Set `[data-reveal]` elements subtly offset (`opacity: 0; transform: translateY(22px) scale(0.985)`), then add `.is-visible` when entering viewport (`threshold: 0.12`) with expo ease-out (`transition: transform 0.65s var(--ease-expo), opacity 0.55s ease`) and per-child `--stagger` delay (`calc(var(--stagger, 0) * 65ms)`). Always fail-open: if JS is disabled or elements are already near top, reveal immediately.

### C. Subtle Pointer-Tracking Specular Glass Sheen
On cards with `.lg-sheen-track` (desktop fine-pointer + no reduced motion), track `--mx` / `--my` on `pointermove` throttled via `requestAnimationFrame` to paint a soft radial light highlight over the glass edge—subtle (`opacity: 0.14` max), crisp, and zero-jank:
```css
.lg-card::after {
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(
    420px circle at var(--mx, 50%) var(--my, 0%),
    rgba(255, 255, 255, 0.16),
    transparent 65%
  );
  opacity: 0;
  transition: opacity 0.35s ease;
  pointer-events: none;
}
.lg-card:hover::after { opacity: 1; }
```

### D. Smooth `<details>` Accordion Disclosure
From Modern Web Guidance (`accordion`):
```css
details.lg-vault::details-content {
  interpolate-size: allow-keywords;
  overflow: clip;
  contain: layout;
}
details.lg-vault:not([open])::details-content {
  block-size: 0;
}
@media (prefers-reduced-motion: no-preference) {
  details.lg-vault::details-content {
    transition: block-size 0.32s var(--ease-expo), content-visibility 0.32s allow-discrete;
  }
}
```

### E. Focus Slide Transition (Visibility Invariant)
Never toggle slides with `display: none/block` when animating! Use `opacity` + `transform` + `visibility` + `pointer-events` so slides smoothly cross-fade/glide at 60fps (`transition: opacity 0.4s var(--ease-expo), transform 0.45s var(--ease-expo), visibility 0.4s`).

---

## 3. Inline SVG Mechanism Diagram Grammar

Every complex section (architecture, transaction lifecycle, normalization split, OS scheduling, network packet flow) deserves an **inline `<svg>` diagram** drawn cleanly with semantic tokens—never raw unstyled boxes:

1. **Accessibility & Responsiveness**: Always include `role="img"`, `aria-label="..."`, `viewBox="0 0 W H"`, and `width: 100%; height: auto;`. Keep SVG text `>= 13px` in viewBox scale so mobile readers can read labels clearly.
2. **Use CSS Variables Inside SVG**: Reference `var(--ink-1)`, `var(--ink-2)`, `var(--accent)`, `var(--glass-2)`, `var(--glass-border-strong)`, `var(--ok)`, `var(--warn)`, `var(--bad)` inside `<svg>` so diagrams automatically adapt when switching between **Dark Obsidian** and **Light Frost** modes!
3. **Draw the Mechanism, Not Just Labels**:
   - Label every arrow with an action verb (`"1. Read Block"`, `"FK ref"`, `"Commit"`).
   - Use distinct shapes: rounded rect = process/table, cylinder (`<path>` + `<ellipse>`) = database/storage, dashed rect = boundary/scope.
   - Animate signal paths smoothly using `stroke-dasharray` + `stroke-dashoffset` flow pulses or step-highlighted active nodes!
4. **Linked Highlighting (`[data-ref]`)**:
   - Give related prose pills and SVG nodes matching `data-ref="key-name"`.
   - Hovering or focusing either highlights all matching parts (`.is-lit`) and dims unrelated diagram nodes (`opacity: 0.3`), giving learners immediate visual-to-text mapping!
