# Interactive Learning Widgets & Dual-Mode UX

Every generated single-file HTML chapter ships with built-in active-learning modules—not passive static cards.

---

## 1. Dual Reading Mode (Study Scroll ↔ Focus Slide Presentation)

Students read chapters linearly while reviewing for exams, whereas teachers project them slide-by-slide in class (`BCA` lectures, workshops, quick revision). Support **both modes seamlessly from the exact same DOM**:

1. **Study Scroll Mode (Default)**:
   - Sticky/collapsible Liquid Glass Table of Contents (highlights active section on scroll via `IntersectionObserver`, displays reading % progress).
   - Top floating glass toolbar with: Chapter title, live instant **Concept Search**, **Dark/Light Frost toggle**, and **`Present Slides (P)`** button.
   - Continuous vertical flow with animated reveals, interactive labs, flashcards, and self-grading quiz.
2. **Focus Slide Presentation Mode (`P` key or toggle button)**:
   - Sets `data-view="present"` on `<body>` (or `.app-shell`).
   - Isolates each `<section class="study-slide">` into a centered, scrollable-safe Liquid Glass stage (`100dvh`, `overflow-y: auto` inside active slide so dense content never clips on smaller laptops!).
   - Floating bottom glass presenter dock: `Prev (←)`, `Slide X / N`, step progress dots, `Exam Notes (S)` toggle, `Exit (Esc / P)`.
   - Full keyboard (`ArrowRight`, `ArrowLeft`, `Space` guarded outside inputs/buttons, `Escape`) + mobile touch swipe support (`>= 50px` horizontal gesture).

---

## 2. Live Search & `Ctrl+F` Find-in-Page Support

1. **Live Concept Filter Bar**:
   - Instant keyword input filters `.topic-card` / `.study-slide` items by title, summary, or tags—showing a live match counter (`"Showing 4 of 12 topics"`), plus quick filter chips (`All`, `Core Rules`, `SQL / Code`, `Exam Traps`).
   - Filter automatically clears cleanly when switching to Focus Slide Mode so no slides get stranded.
2. **Native Searchable Disclosures**:
   - Prefer native `<details class="lg-vault">` for Exam Vault deep-dives (automatically opened by Chromium/modern `Ctrl+F` matches!).
   - For custom tabbed panels (`[role="tabpanel"]`), use `hidden="until-found"` on inactive panels and listen to `beforematch` so browser `Ctrl+F` auto-switches to the matching tab!

---

## 3. Domain-Specific Interactive Simulators & Steppers

Include at least **one interactive concept lab** tailored directly to the chapter's core mechanism:
- **Step-by-Step Mechanism Stepper**: Multi-stage walkthrough (`Step 1` -> `Step 2` -> `Step 3`) with Next/Prev/Reset buttons that update both an inline SVG diagram AND a concise 2-line explanation (e.g., *Unnormalized Table -> 1NF Atomic Cells -> 2NF Split Partial Keys -> 3NF Remove Transitive Links*, or *ACID Transaction State: Active -> Partially Committed -> Committed / Aborted -> Rolled Back*).
- **Interactive Comparison / Code Tabs**: Accessible `role="tablist"` + `role="tab"` + `role="tabpanel"` switching cleanly between related concepts (e.g., *Keys Comparison*, *SQL vs Relational Algebra*, *Locking vs Timestamping*) with keyboard arrow navigation and 1-click Copy button on every code/SQL snippet.

---

## 4. Active Recall: Flashcards & Self-Grading Chapter Quiz

Synthesized from `visual-cognition-slides/PEDAGOGY.md` (*Retrieval Practice* + *Spacing Effect* + *Misconception Confrontation*):

1. **Interactive Flip Flashcards**:
   - 3D CSS perspective flip (`transform-style: preserve-3d`, `backface-visibility: hidden`, GPU `rotateY(180deg)`) triggered by click OR `Enter`/`Space` (keyboard accessible button/role).
   - Front = concise question/term; Back = 2-line plain-English answer + memory hook.
   - Includes `"Shuffle"` and `"Mark Known"` mastery progress counter (`X / Y mastered`).
2. **Instant-Feedback Concept Quiz**:
   - 5–8 multiple-choice / misconception-trap questions generated strictly from the source chapter.
   - Clicking an option immediately locks that question, highlights `✓ Correct` or `✗ Trap`, reveals a 2-line **Why** explanation, and updates the chapter mastery score bar (`Score: 4 / 6`).
   - Includes a `"Reset Quiz"` button so students can re-test before exams.
