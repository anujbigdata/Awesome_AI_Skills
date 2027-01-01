# Research Synthesis: Top 10 HTML Skill & Design Repositories

This document synthesizes the architecture, visual design systems, animation pipelines, cognitive pedagogy, and anti-AI-slop rules extracted from the 10 cloned repositories in `reference/` (sourced from [`ToseaAI/awesome-html-slide-skills`](https://github.com/ToseaAI/awesome-html-slide-skills)).

---

## 1. Repository Inventory & Core Takeaways

| # | Repository | Stars | Key Architectural & Frontend Strengths Adopted |
| --- | --- | --- | --- |
| 1 | `reference/frontend-slides` | 35.4k | Phased workflow, "show don't tell" preview discipline, `visibility` vs `display` slide transitions, `cubic-bezier(0.16, 1, 0.3, 1)` expo easing, print rules, `prefers-reduced-motion` guard. |
| 2 | `reference/huashu-design` | 33.1k | True **Liquid Glass** optical specimen (`02-liquid-glass.html`, `backdrop-filter: blur(22px) saturate(180%) brightness(...)`), OKLCH color derivation, pixel-contrast awareness, multi-runtime detection, automated visual lint criteria. |
| 3 | `reference/guizang-ppt-skill` | 31.9k | Typographic weight-vs-size ladder, dual-constraint fluid sizing, speaker-notes separation, multi-channel presenter sync, low-power toggle (`B` key), strict visual hierarchy. |
| 4 | `reference/dashi-ppt-skill` | 12.2k | 20 standardized content page roles (`metrics`, `comparison`, `process`, `relationship`, `risks`, etc.), offline single-file HTML export guarantees, OpenAI/Codex `agents/openai.yaml` metadata pattern. |
| 5 | `reference/visual-explainer` | 12.0k | **Universal cross-agent adapter layout** (`configs/*` for Antigravity, Codex, Copilot, Cursor, OpenCode, OpenClaw), answer-first takeaway headings, ASD-STE100 plain language, hand-drawn mechanism SVGs, `[data-ref]` linked highlighting, interactive steppers, zero-override `:where()` CSS layering. |
| 6 | `reference/html-ppt-skill` | 9.6k | Dedicated `glassmorphism.css` & `aurora.css` tokens, `--accent-ink` contrast contract, 27 CSS + 20 canvas animations (`fx-runtime.js`), lifecycle-safe animation triggers, tabular counters, `course-module` structure. |
| 7 | `reference/beautiful-html-templates` | 5.3k | O(1) metadata index (`index.json`), closed design-system integrity (never mix mismatched aesthetics), keyboard/touch/hash stage navigation patterns. |
| 8 | `reference/ppt-agent-skill` | 283 | **visionOS Liquid Glass** reference (`liquid_glass.html` with 5 ambient blurred orbs, `.grain`, top `.sheen`, dual inner highlights + outer depth shadows), 40+ data-to-visual routing rules, 18 pure HTML/CSS/SVG charts, Stephen Few & Mayer cognitive-load controls. |
| 9 | `reference/visual-cognition-slides` | 95 | **Cognitive science & instructional design** (`PEDAGOGY.md`): Dual Coding, 6 knowledge types (Conceptual, Procedural, Narrative, Relational, Metacognitive, Data), 5-step Analogy Bridging, error-first misconception confrontation, interactive retrieval practice (quizzes & manipulatives). |
| 10 | `reference/skills-slides` | 39 | 10-point **Anti-AI-Slop Checklist**, WCAG AA contrast enforcement (`color-mix` muted ink), compositor-only animation rule (`transform` + `opacity` only), 3D tilt, magnetic hover, `@property` animated conic borders. |

---

## 2. Distilled Engineering Principles for Our Skill

### A. Universal Cross-Agent Compatibility
Borrowed from `visual-explainer`, `huashu-design`, and `dashi-ppt-skill`:
1. **Single Canonical Skill Core (`skills/liquid-study-html/SKILL.md`)** using the open AgentSkills YAML frontmatter (`name`, `description`) and progressive-disclosure `references/` directory so agents only load deep specs when authoring.
2. **Zero-Duplication Root Adapters**:
   - `AGENTS.md` (Antigravity, Codex, Cursor, OpenCode, OpenClaw, Copilot)
   - `GEMINI.md` (Antigravity / Gemini CLI)
   - `CLAUDE.md` + `.claude-plugin/marketplace.json` (Claude Code)
   - `.agents/skills/liquid-study-html/SKILL.md` (workspace auto-discovery)
   - `prompts/UNIVERSAL_CHAT_PROMPT.md` (standalone copy-paste prompt for web-based ChatGPT, Gemini, DeepSeek, and Claude with no filesystem skill loader)
   - `scripts/install.ps1` & `scripts/install.sh` (one-command global installer)

### B. Cognitive Simplification Without Topic Loss
Synthesized from `visual-cognition-slides` + `visual-explainer` + `ppt-agent-skill`:
1. **Topic Inventory Ledger**: Extract an exhaustive numbered checklist of every topic, subtopic, definition, rule, formula, code/SQL query, and edge case *before* drafting HTML.
2. **10-to-4 Compression Protocol**: Rewrite dense 10-line academic paragraphs into **3–4 plain-English lines** using active voice, everyday analogies, bold anchor keywords, and answer-first headings (`"3NF removes transitive dependencies"`, not `"Section 4: 3NF"`).
3. **Zero-Drop Progressive Depth**: Keep the primary surface clean and intuitive (4 lines + visual diagram), while placing formal textbook definitions, edge cases, and exam proofs inside searchable `<details>` deep-dives (`Ctrl+F` friendly).
4. **Active Retrieval & Dual Coding**: Every section pairs simplified explanation with an inline SVG mechanism diagram or interactive stepper, plus chapter-wide clickable flashcards and instant-feedback quiz checkpoints.

### C. Calibrated Liquid Glass Design System
Synthesized from `ppt-agent-skill/liquid_glass.html`, `huashu-design/02-liquid-glass.html`, `html-ppt-skill`, and `skills-slides`:
1. **Multi-Layer Atmospheric Stage**: Slow-drifting radial blurred ambient orbs (`transform`-animated on GPU only) + subtle surface grain texture behind translucent panels.
2. **Refractive Glass Anatomy**:
   - `backdrop-filter: blur(26px) saturate(180%)`
   - Top & left specular rim highlight (`inset 0 1px 0 rgba(...)`) + soft top `.lg-sheen` gradient
   - Subtle bottom edge shadow + multi-tier ambient elevation (`--shadow-sm / md / lg`)
3. **Contrast & Dual-Theme Safety**:
   - Calibrated glass tint opacity + optional contrast scrim so body text guarantees `>= 4.5:1` WCAG AA readability in both **Midnight Obsidian Glass** (dark) and **Arctic Crystal Frost** (light) modes.
   - Explicit `--accent-ink` token for text over accent pills/buttons (`never` hardcoded `#fff`/`#000`).

### D. Smooth 60fps Motion & Dual-Mode Learning UX
Synthesized from `skills-slides`, `html-ppt-skill`, `frontend-slides`, and Modern Web Guidance:
1. **Compositor-Only Motion**: Animate strictly `transform` and `opacity` (plus native `animation-timeline: scroll()` progress bar with JS scroll fallback and `::details-content` smooth disclosure with `prefers-reduced-motion` bypass).
2. **Dual Reading Mode**:
   - **Study Scroll Mode**: Continuous chapter view with sticky glass TOC, live concept search, difficulty/tag filters, interactive labs, flashcards, and self-grading quiz.
   - **Focus Slide / Present Mode**: 1-click switch (`P` key or top-bar pill) presenting each topic block as a full-screen animated study slide with keyboard (`←`/`→`), touch swipe, and quick-review notes.
3. **Anti-AI-Slop & Automated Validation**:
   - Mandatory non-generic typography pairing (`Plus Jakarta Sans` / `Space Grotesk` / `Instrument Serif` / `JetBrains Mono` with clean fallbacks), zero purple-on-white slop, zero placeholders, and automated verification via `scripts/validate_html.py`.
