# Anti-AI-Slop & Quality Verification Checklist

Synthesized from `skills-slides/references/anti-slop-checklist.md`, `guizang-ppt-skill/references/checklist.md`, `huashu-design/scripts/design_lint.py`, and `ppt-agent-skill/references/strict-mode.md`.

Run through every check before delivering any generated `.html` file:

## A. Content & Simplification Integrity
1. [ ] **100% Topic Ledger Coverage**: Every heading, subtopic, definition, rule, formula, SQL/code example, and edge case from the source input appears in the HTML. Zero silent omissions, zero `"etc."` shortcuts.
2. [ ] **10-to-4 Simplification Achieved**: No raw 10-line textbook walls on main cards. Each main concept uses an answer-first headline, 1-line Core Idea, 3–4 crisp plain-English lines, and a relatable analogy. Formal definitions live inside expandable `<details>` Exam Vaults.
3. [ ] **Zero Placeholder Copy**: Zero `TODO`, `TBD`, `Lorem ipsum`, `[insert ...]`, or fake boilerplate numbers.

## B. Liquid Glass & Visual Craft
4. [ ] **Calibrated Liquid Glass Tokens**: Uses `--glass-1/2/3`, `backdrop-filter: blur(...) saturate(180%)`, top specular `inset 0 1px 0`, soft `.lg-sheen`, and GPU-only ambient gradient orbs—NO flat opaque grey boxes or messy overlapping gradients.
5. [ ] **No Generic AI-Slop Aesthetics**: Does NOT rely on `Inter`/`Arial` alone as display font, does NOT use default `#667eea → #764ba2` purple-on-white slop, and uses intentional typography (`Plus Jakarta Sans` / `Instrument Serif` / `JetBrains Mono` or equivalent pairing) with `tabular-nums` on numbers.
6. [ ] **WCAG AA Contrast (`>= 4.5:1`) in Both Modes**: Text over glass passes high contrast in both **Dark Obsidian** and **Light Crystal Frost** modes; accent pills/buttons always pair `--accent` background with `--accent-ink` foreground.
7. [ ] **Visual Hierarchy & Rhythm**: Varied card layouts (hero KPI/metrics, 2-col comparisons, interactive SVG diagrams, code blocks, flashcards, quiz)—never 10 identical boring text boxes in a row.

## C. Interactivity, Motion & Accessibility
8. [ ] **Single-File Self-Contained**: All CSS, JS, and SVG diagrams live inside the single `.html` file. Zero local broken `<link>`/`<script src>`/`<img>` references.
9. [ ] **60fps Smooth Motion + Reduced Motion Guard**: Animations touch only `transform` and `opacity`; includes `@media (prefers-reduced-motion: reduce)` CSS overrides and JS `matchMedia` checks.
10. [ ] **Dual Mode & Search Working**: Study Scroll mode, Focus Slide Presentation mode (`P`, `←`/`→`), Theme toggle (`Dark/Light`), Live Concept Search, Interactive Lab/Stepper, Flashcards, and Quiz all work cleanly with zero console errors.
11. [ ] **Keyboard & `Ctrl+F` Accessible**: Native `<button>` / `<details>` / ARIA `tablist` controls work via keyboard (`Tab`, `Enter`, `Space`, arrows); hidden tabs use `hidden="until-found"` with `beforematch`.
12. [ ] **Automated Validation Pass**: `python skills/liquid-study-html/scripts/validate_html.py <output.html>` passes with `0` errors.
