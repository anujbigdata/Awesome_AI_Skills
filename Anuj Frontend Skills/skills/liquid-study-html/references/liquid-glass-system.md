# Calibrated Liquid Glass Design System

Synthesized from `huashu-design` (`02-liquid-glass.html`), `ppt-agent-skill` (`liquid_glass.html`), `html-ppt-skill` (`glassmorphism.css`, `aurora.css`), `skills-slides` (`anti-slop-checklist.md`), and Modern Web Guidance (`dark-mode-toggle`).

---

## 1. Why Most Glassmorphism Fails (and How Liquid Glass Fixes It)

Generic AI glassmorphism dumps low-opacity white boxes over busy neon purple gradients, producing unreadable 2.5:1 contrast, muddy borders, and heavy blur lag.

Our **Calibrated Liquid Glass** solves all three:
1. **Optical Specular Refraction**: Every glass panel combines a subtle top-edge light catch (`inset 0 1px 0`), soft directional sheen gradient (`.lg-sheen`), crisp semi-transparent rim border, and soft outer depth shadow.
2. **Calibrated Contrast Scrim**: Text sits over a tuned translucent backdrop (`--glass-surface`) paired with high-contrast ink (`--ink-1`, `--ink-2`) guaranteeing `>= 4.5:1` WCAG AA readability in both Dark and Light modes.
3. **Adaptive Light Frost + Dark Obsidian Modes**: Students read for hours—give them a 1-click theme toggle (`System / Dark Obsidian / Light Crystal Frost`) built on `<meta name="color-scheme" content="light dark">` with zero FOUC!

---

## 2. Adaptive Theme Architecture (Zero-FOUC Standard)

Place immediately in `<head>` so the browser never flashes the wrong theme before paint:

```html
<meta name="color-scheme" content="light dark">
<script>
  try {
    const saved = localStorage.getItem('lg-study-theme');
    if (saved === 'light' || saved === 'dark') {
      document.querySelector('meta[name="color-scheme"]').content = saved;
    }
  } catch (_) {}
</script>
```

Reflect the `<meta>` override directly in `:root` CSS using `light-dark()` + `:has()` (so even if JS is blocked, CSS honors OS preference cleanly):

```css
:root {
  color-scheme: light dark;
}
:root:has(> head > meta[name="color-scheme"][content="dark"]) {
  color-scheme: dark;
}
:root:has(> head > meta[name="color-scheme"][content="light"]) {
  color-scheme: light;
}
```

---

## 3. Core Design Token Contract

Use `light-dark(lightValue, darkValue)` across all semantic tokens so **100% of colors adapt seamlessly** without duplicating CSS selectors:

```css
:root {
  /* Atmospheric Canvas */
  --bg-canvas: light-dark(#e9f1fb, #060b18);
  --bg-deep: light-dark(#dce8f8, #040711);

  /* Ambient Orb Palette (Ocean Sapphire + Teal + Warm Coral/Amber highlight) */
  --orb-1: light-dark(rgba(56, 152, 255, 0.34), rgba(56, 189, 248, 0.28));
  --orb-2: light-dark(rgba(45, 212, 191, 0.28), rgba(45, 212, 191, 0.22));
  --orb-3: light-dark(rgba(167, 139, 250, 0.24), rgba(129, 140, 248, 0.22));
  --orb-4: light-dark(rgba(251, 146, 60, 0.16), rgba(244, 114, 182, 0.14));

  /* 3-Tier Liquid Glass Surfaces */
  --glass-1: light-dark(rgba(255, 255, 255, 0.58), rgba(15, 23, 46, 0.56));
  --glass-2: light-dark(rgba(255, 255, 255, 0.74), rgba(22, 34, 64, 0.70));
  --glass-3: light-dark(rgba(255, 255, 255, 0.88), rgba(30, 45, 82, 0.82));
  --glass-pill: light-dark(rgba(255, 255, 255, 0.65), rgba(255, 255, 255, 0.10));

  /* Optical Specular Rim & Borders */
  --glass-border: light-dark(rgba(255, 255, 255, 0.82), rgba(255, 255, 255, 0.18));
  --glass-border-strong: light-dark(rgba(14, 116, 144, 0.26), rgba(125, 211, 252, 0.36));
  --glass-specular: light-dark(rgba(255, 255, 255, 0.95), rgba(255, 255, 255, 0.42));
  --glass-rim-bottom: light-dark(rgba(15, 23, 42, 0.08), rgba(255, 255, 255, 0.07));
  --glass-sheen: light-dark(
    linear-gradient(180deg, rgba(255, 255, 255, 0.55) 0%, rgba(255, 255, 255, 0) 100%),
    linear-gradient(180deg, rgba(255, 255, 255, 0.16) 0%, rgba(255, 255, 255, 0) 100%)
  );

  /* Typography & Guaranteed WCAG AA Ink */
  --ink-1: light-dark(#0c162c, #f4f7ff);
  --ink-2: light-dark(#2a3b5c, #cbd7ee);
  --ink-3: light-dark(#4f6285, #8fa3c7);

  /* Accents + Explicit Contrast-Safe --accent-ink */
  --accent: light-dark(#0369a1, #5eead4);
  --accent-2: light-dark(#0f766e, #7dd3fc);
  --accent-warm: light-dark(#c2410c, #fbbf24);
  --accent-ink: light-dark(#ffffff, #04131c);
  --accent-soft: light-dark(rgba(3, 105, 161, 0.11), rgba(94, 234, 212, 0.14));

  /* Semantic Status Colors */
  --ok: light-dark(#15803d, #6ee7b7);
  --ok-soft: light-dark(rgba(21, 128, 61, 0.12), rgba(110, 231, 183, 0.14));
  --warn: light-dark(#b45309, #fcd34d);
  --warn-soft: light-dark(rgba(180, 83, 9, 0.12), rgba(252, 211, 77, 0.14));
  --bad: light-dark(#b91c1c, #fda4af);
  --bad-soft: light-dark(rgba(185, 28, 28, 0.12), rgba(253, 164, 175, 0.14));

  /* 3-Tier Depth Shadows */
  --shadow-sm: light-dark(0 4px 14px rgba(15, 35, 75, 0.07), 0 6px 18px rgba(0, 0, 0, 0.28));
  --shadow-md: light-dark(0 16px 38px rgba(15, 35, 75, 0.10), 0 18px 44px rgba(0, 0, 0, 0.40));
  --shadow-lg: light-dark(0 26px 64px rgba(15, 35, 75, 0.14), 0 28px 72px rgba(0, 0, 0, 0.52));

  /* Fluid Type Scale & Radii */
  --font-display: 'Plus Jakarta Sans', 'Outfit', system-ui, sans-serif;
  --font-serif: 'Instrument Serif', Georgia, serif;
  --font-body: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, 'Cascadia Code', monospace;

  --fs-hero: clamp(2.1rem, 4.4vw, 3.6rem);
  --fs-h2: clamp(1.35rem, 2.5vw, 1.95rem);
  --fs-h3: clamp(1.05rem, 1.5vw, 1.25rem);
  --fs-body: clamp(0.95rem, 1.05vw, 1.05rem);
  --fs-small: clamp(0.8rem, 0.9vw, 0.875rem);

  --radius-lg: 24px;
  --radius-md: 18px;
  --radius-sm: 12px;
  --radius-pill: 999px;
  --ease-expo: cubic-bezier(0.16, 1, 0.3, 1);
}
```

---

## 4. Liquid Glass Panel Recipe

Every `.lg-card` / `.lg-panel` applies frosted glass + specular edge refraction + pointer-reactive subtle sheen:

```css
.lg-card {
  position: relative;
  overflow: hidden;
  border-radius: var(--radius-lg);
  background: var(--glass-1);
  backdrop-filter: blur(26px) saturate(180%);
  -webkit-backdrop-filter: blur(26px) saturate(180%);
  border: 1px solid var(--glass-border);
  box-shadow:
    var(--shadow-md),
    inset 0 1px 0 var(--glass-specular),
    inset 0 -1px 0 var(--glass-rim-bottom);
  transition: transform 0.35s var(--ease-expo), border-color 0.25s ease, box-shadow 0.35s var(--ease-expo);
}

.lg-card::before {
  content: "";
  position: absolute;
  inset: 0 0 auto 0;
  height: 48%;
  background: var(--glass-sheen);
  pointer-events: none;
  border-radius: inherit;
}
```

### Typography Hierarchy & Visual Discipline
- **Display + Italic Serif Accent**: Combine bold tight-tracked geometric sans (`letter-spacing: -0.03em`) with italic serif `<em>` words inside hero titles (`font-family: var(--font-serif); font-style: italic; font-weight: 400;`) for signature Apple/editorial polish.
- **Tabular Numbers**: Apply `font-variant-numeric: tabular-nums` on every KPI, step counter, timer, and table cell.
- **Bans**: Never pair `Inter` or `Arial` alone as hero display font; never use generic purple (`#667eea` -> `#764ba2`) on pure `#ffffff`.
- **Max 1 focal accent card per section**: Avoid coloring every card identically; mix `.lg-card` (standard), `.lg-card.is-accent` (1 spotlight card), and clean `.lg-outline` comparison blocks.
