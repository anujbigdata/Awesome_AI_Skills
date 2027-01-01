# `anuj-frontend-skills` — Universal Liquid Glass Educational HTML Skill

Turn any dense article, lecture notes, or 100-page textbook chapter (e.g., BCA subjects like **DBMS, OS, Computer Networks, DSA, Java**) into **one single, self-contained, ultra-smooth Liquid Glass `.html` file**—compatible with **every AI coding agent and chat model**.

---

## What Makes This Skill Different

1. **Zero Topic Loss + 10-to-4 Simplification**:
   - Builds an explicit **Topic Inventory Ledger** first so **no subtopic, rule, formula, SQL syntax, or exam trap is ever missed**.
   - Rewrites dense 10-line textbook explanations into **~3–4 simple, plain-English lines** backed by an **everyday analogy** and **answer-first heading**.
   - Stores formal definitions, proofs, and viva questions inside searchable `<details>` **Exam Vaults** (`Ctrl+F` friendly).
2. **Calibrated Liquid Glass Aesthetic**:
   - Multi-layered frosted glass (`backdrop-filter: blur(...) saturate(180%)`), top specular rim highlights, subtle sheen gradients, and GPU-drifting ambient light orbs.
   - Instant **Dark Obsidian Glass** ↔ **Light Crystal Frost Glass** toggle with guaranteed WCAG AA (`>= 4.5:1`) readability.
3. **Interactive Learning + Smooth 60fps Motion**:
   - **Study Scroll Mode** (sticky glass TOC, scroll progress bar, live search & filter chips).
   - **1-Click Focus Slide Presentation Mode** (`P` key or button, `←`/`→` arrows, touch swipe, speaker/exam notes).
   - **Inline SVG Mechanism Diagrams** with hover-linked highlights (`[data-ref]`) + **Interactive Step-by-Step Simulator**.
   - **Flip Flashcards** (mastery counter) + **Instant-Feedback Chapter Quiz**.
   - **Zero external dependencies**: one offline-ready `.html` file.
4. **Truly Universal (Agent-Agnostic)**:
   - Works out of the box with **Antigravity**, **Claude Code**, **OpenAI Codex CLI**, **Cursor**, **OpenCode**, **OpenClaw**, **Copilot**, AND browser chat models (**ChatGPT, Google Gemini, DeepSeek, Claude Web**).

---

## Repository Structure

- [`skills/liquid-study-html/SKILL.md`](skills/liquid-study-html/SKILL.md) — Canonical skill specification (Open AgentSkills standard)
- [`skills/liquid-study-html/references/`](skills/liquid-study-html/references/) — Simplification protocol, Liquid Glass design tokens, 60fps animations & SVGs, interactive widgets, and anti-slop checklist
- [`skills/liquid-study-html/templates/liquid-glass-shell.html`](skills/liquid-study-html/templates/liquid-glass-shell.html) — Clean baseline HTML/CSS/JS shell
- [`skills/liquid-study-html/scripts/validate_html.py`](skills/liquid-study-html/scripts/validate_html.py) — Automated HTML quality & self-containment validator
- [`prompts/UNIVERSAL_CHAT_PROMPT.md`](prompts/UNIVERSAL_CHAT_PROMPT.md) — Copy-paste prompt for ChatGPT, Gemini Web, DeepSeek, and Claude Web
- [`examples/dbms-normalization-liquid-glass.html`](examples/dbms-normalization-liquid-glass.html) — Full BCA DBMS interactive reference HTML generated with this skill
- [`docs/RESEARCH_SYNTHESIS.md`](docs/RESEARCH_SYNTHESIS.md) — Architectural & frontend synthesis of the Top 10 cloned reference repos in `reference/`

---

## Quick Start

### 1. One-Command Online Install (`npx skills add`)
Install directly from GitHub into any coding agent (Antigravity, Claude Code, Codex, Cursor, OpenCode, Copilot):

```bash
# Install into a specific project folder (run inside your project directory)
npx skills add anujbigdata/Awesome_AI_Skills --skill liquid-study-html

# Install globally (user-wide across all projects)
npx skills add anujbigdata/Awesome_AI_Skills --skill liquid-study-html -g
```

### 2. Local Installer Scripts (Windows / macOS / Linux)
Run the one-step global installer:
- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\scripts\install.ps1
  ```
- **macOS / Linux**:
  ```bash
  bash ./scripts/install.sh
  ```
Or open this repository directly—`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `SKILL.md`, and `.agents/skills/liquid-study-html/SKILL.md` are pre-wired automatically.

### 2. Web AI Models (ChatGPT, Gemini, DeepSeek, Claude Web)
Copy the system prompt from [`prompts/UNIVERSAL_CHAT_PROMPT.md`](prompts/UNIVERSAL_CHAT_PROMPT.md), paste your textbook chapter or article, and save the generated `.html` response.

### 3. Validate Any Generated `.html` File
```bash
python skills/liquid-study-html/scripts/validate_html.py examples/dbms-normalization-liquid-glass.html
```
