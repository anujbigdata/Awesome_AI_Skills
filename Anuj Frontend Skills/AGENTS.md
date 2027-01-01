# Universal Agent Instructions — Liquid Study HTML Skill

When working in this repository—or whenever the user asks to convert an article, lecture notes, PDF/text excerpt, or book chapter into a single interactive HTML page—read and follow the canonical skill specification at:

- [`skills/liquid-study-html/SKILL.md`](skills/liquid-study-html/SKILL.md)

## Non-Negotiable Core Rules

1. **Zero Topic Loss + 10-to-4 Simplification**: Build an explicit Topic Inventory Ledger covering 100% of topics, subtopics, definitions, formulas, code/SQL examples, and edge cases from the source text. Never rewrite line-by-line textbook walls; compress dense 10-line prose into ~4 crisp, plain-English lines with a real-world analogy, bold anchor terms, and answer-first headings—while placing formal exam definitions inside searchable `<details>` blocks.
2. **Single Self-Contained `.html` File**: Output one offline-ready `.html` file with inline CSS, inline JS, and inline SVG diagrams (only optional Google Fonts `<link>` with clean system fallbacks). Zero build steps, zero local external assets.
3. **Calibrated Liquid Glass Design**: Use multi-layer translucent surfaces (`backdrop-filter: blur(...) saturate(180%)`), specular top rim highlights (`inset 0 1px 0`), ambient drifting gradient orbs, light/dark adaptive Liquid Glass themes (`light-dark()` / `<meta name="color-scheme">`), and guaranteed WCAG AA (`>= 4.5:1`) contrast.
4. **High Interactivity & Smooth 60fps Motion**: Include Study Scroll Mode + 1-click Focus Slide Presentation Mode (`←`/`→`), live concept search, interactive inline SVG/stepper diagrams, clickable flashcards, self-grading chapter quiz, compositor-only (`transform`/`opacity`) animations, and full `prefers-reduced-motion` + `Ctrl+F` find-in-page accessibility.
5. **Validate Before Delivery**: Run `python skills/liquid-study-html/scripts/validate_html.py <output.html>` (when Python is available) and verify zero errors, zero placeholder text, and 100% Topic Ledger coverage.
