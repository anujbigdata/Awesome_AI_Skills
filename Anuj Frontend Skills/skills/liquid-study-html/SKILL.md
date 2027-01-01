---
name: liquid-study-html
description: >-
  Convert any article, study notes, or book chapter (short or 100+ pages) into a
  single, self-contained, zero-dependency Liquid Glass interactive HTML file.
  Simplifies dense prose (~10 lines into ~4 plain-English lines) without
  missing any topic, pairing dual-coding SVG diagrams, smooth 60fps animations,
  flashcards, quizzes, and a Study Scroll + Focus Slide Presentation mode.
  Works universally across all coding agents and chat AI models.
metadata:
  author: Anuj Singh
  version: "1.0.0"
  compatibility: Claude Code, Antigravity, Codex, Cursor, OpenCode, Gemini, ChatGPT, DeepSeek
---

# Liquid Study HTML — Universal Chapter-to-Interactive-Web Skill

Transform any source text — from a 50-line article to a full 100-page textbook chapter (e.g., DBMS, OS, Computer Networks, DSA, Economics, Biology) — into **one offline-ready `.html` file** rendered in calibrated **Liquid Glass** aesthetics with smooth 60fps motion and active-learning interactivity.

## Core Contract (Never Break These 5 Rules)

1. **100% Topic Coverage, Zero Line-by-Line Copying**: Extract an explicit **Topic Inventory Ledger** covering every heading, subtopic, definition, rule, formula, SQL/code example, and edge case in the input before writing HTML.
2. **10-to-4 Plain-English Simplification**: Distill dense textbook paragraphs (~10 lines) into **~3–4 crisp, intuitive lines** using everyday analogies, bold anchor terms, and answer-first headings. Store formal exam definitions, proofs, and edge cases inside searchable `<details>` deep-dives so nothing is lost and `Ctrl+F` finds everything.
3. **Single Self-Contained `.html` File**: Emit one standalone `.html` file with inline CSS, inline JS, and inline SVGs. No npm build, no external scripts, no broken local asset paths. (Google Fonts `<link>` is optional with clean system fallbacks.)
4. **Calibrated Liquid Glass & High Contrast**: Multi-layered frosted glass (`backdrop-filter: blur(...) saturate(180%)`), specular top rim highlights, drifting GPU-only gradient orbs, adaptive **Dark Obsidian** + **Light Frost** theme toggle, and guaranteed WCAG AA (`>= 4.5:1`) text contrast.
5. **Interactive Dual-Mode Learning**: Ship **Study Scroll Mode** (sticky glass TOC, scroll progress bar, search/tag filter, interactive labs/steppers, click-to-flip flashcards, self-grading quiz) AND 1-click **Focus Slide Presentation Mode** (`P` key, `←`/`→` keyboard & touch swipe).

---

## Mandatory 4-Phase Workflow

### Phase 1: Audit & Topic Inventory Ledger (Before Writing HTML)
Read [`references/simplification-protocol.md`](./references/simplification-protocol.md).
- Parse the entire user source text (or chunk large 50–100+ page chapters section by section).
- Output (internally or briefly in your plan) a numbered **Topic Inventory Ledger** listing every concept, subtopic, definition, syntax/formula, comparison, and edge case.
- Classify each item by knowledge type (`Conceptual`, `Procedural`, `Relational`, `Comparison`, `Code/Formula`, `Data`) to pick the right visual primitive (Analogy Card, Stepper, Inline SVG Diagram, Comparison Grid, Interactive Simulator).

### Phase 2: Pedagogical Simplification & Blueprint
Read [`references/simplification-protocol.md`](./references/simplification-protocol.md) and [`references/interactive-widgets.md`](./references/interactive-widgets.md).
- Convert each Topic Ledger item into:
  - **Answer-first headline** (e.g., *"3NF eliminates transitive dependencies between non-key columns"*, not *"Section 3: 3NF"*).
  - **1-Line Core Idea** pill.
  - **Simplified 3–4 Line Explanation** in plain words + **Real-World Analogy**.
  - **Visual / Interactive Mechanism** (inline SVG diagram, animated stepper, SQL/code walkthrough, or comparison matrix).
  - **Expandable `<details>` Exam Vault** holding formal textbook definitions, formulas, edge cases, and viva/exam tips.
- Author **Flashcards** (every key term/concept) and a **Self-Grading Quiz** (testing misconceptions, not rote memory).

### Phase 3: Liquid Glass Assembly & 60fps Motion
Read [`references/liquid-glass-system.md`](./references/liquid-glass-system.md) and [`references/animation-and-svg.md`](./references/animation-and-svg.md).
- Start from [`templates/liquid-glass-shell.html`](./templates/liquid-glass-shell.html) as the architectural blueprint (adapting domain motifs, SVG diagrams, interactive labs, flashcards, and quiz data to the chapter).
- Enforce:
  - Adaptive `<meta name="color-scheme" content="light dark">` + FOUC-prevention script + Light/Dark toggle.
  - Compositor-only animations (`transform`, `opacity`), native CSS `animation-timeline: scroll()` progress bar with scroll-listener fallback, `IntersectionObserver` staggered reveals, subtle pointer-tracking glass sheen, and `@media (prefers-reduced-motion: reduce)`.
  - `[data-ref]` linked highlighting between prose concepts and SVG diagram parts where diagrams explain multi-part systems.

### Phase 4: Anti-Slop Audit & Validation
Read [`references/anti-slop-checklist.md`](./references/anti-slop-checklist.md).
- Cross-check every item in your Topic Inventory Ledger against the rendered HTML sections — verify **0 missing topics**.
- If Python is available, run the validator script:
  ```bash
  python skills/liquid-study-html/scripts/validate_html.py path/to/output.html
  ```
- Fix every reported error or warning before presenting the finished `.html` file to the user.

---

## Reference Map (Load On Demand)

| File | When to Read | Purpose |
| --- | --- | --- |
| [`references/simplification-protocol.md`](./references/simplification-protocol.md) | Always (Phase 1–2) | Topic Inventory Ledger, 10-to-4 compression rules, analogy rules, 100-page chunking strategy |
| [`references/liquid-glass-system.md`](./references/liquid-glass-system.md) | Phase 3 | Liquid Glass CSS tokens, specular borders, dark/light frost themes, WCAG AA contrast safeguards |
| [`references/animation-and-svg.md`](./references/animation-and-svg.md) | Phase 3 | 60fps GPU animation recipes, scroll progress, smooth `<details>`, inline SVG diagram grammar |
| [`references/interactive-widgets.md`](./references/interactive-widgets.md) | Phase 2–3 | Study/Slide dual mode, live search, interactive steppers, flashcards, self-grading quiz |
| [`references/anti-slop-checklist.md`](./references/anti-slop-checklist.md) | Phase 4 | 12-point quality & visual craft gate before delivery |
| [`templates/liquid-glass-shell.html`](./templates/liquid-glass-shell.html) | Phase 3 | Complete baseline single-file HTML/CSS/JS template |
| [`scripts/validate_html.py`](./scripts/validate_html.py) | Phase 4 | Automated self-containment, contrast token, motion guard & structure checker |
