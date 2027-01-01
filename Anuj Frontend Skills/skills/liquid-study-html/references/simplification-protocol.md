# Pedagogical Simplification Protocol (10-to-4 Compression + Zero Topic Loss)

Synthesized from cognitive-science & visual-explanation craft (`visual-cognition-slides`, `visual-explainer`, and `ppt-agent-skill`).

---

## 1. The Golden Rule: Simplify the Words, Never Drop the Topics

When a student or teacher feeds a dense textbook chapter (say 100 lines or 100 pages of DBMS, OS, or Networking theory), **never**:
- Copy-paste 10-line academic paragraphs verbatim onto cards.
- Summarize so aggressively that entire subtopics, exceptions, normal forms, or formulas disappear.

Instead, execute **Topic-Complete Simplification**:
> **100% of concepts survive** in the **Topic Inventory Ledger**, while every 10 lines of bloated prose is rewritten into **~3–4 plain-English lines** backed by a visual diagram or interactive example.

---

## 2. Step 1 — Build the Topic Inventory Ledger

Before generating HTML, scan the entire source text and list every discrete unit:
- `T1, T2, ...`: Every major heading & subheading
- `D1, D2, ...`: Every formal definition or theorem
- `R1, R2, ...`: Every rule, property, or condition (e.g., ACID's 4 properties, 1NF/2NF/3NF/BCNF rules)
- `C1, C2, ...`: Every syntax/code/SQL block or mathematical formula
- `E1, E2, ...`: Every real-world example, edge case, or "difference between X & Y" comparison

**Audit rule**: Every ID (`T1..Tn`, `D1..Dn`, `R1..Rn`, `C1..Cn`, `E1..En`) MUST appear in at least one card, diagram, interactive stepper, or expandable `<details>` Exam Vault in the final HTML.

---

## 3. Step 2 — The 10-to-4 Compression Formula

Transform dense academic text into four crisp layers per concept block:

1. **Answer-First Heading (≤ 10 words)**
   - Bad: `Section 4.2: Second Normal Form (2NF)`
   - Good: `2NF removes partial dependency on composite keys`
2. **Core Idea Pill (1 sentence, ≤ 18 words)**
   - Plain intuition: *"Every non-key column must depend on the ENTIRE primary key, not just half of it."*
3. **Simplified Body (3–4 short lines / micro-bullets, ~40–60% shorter than source)**
   - Active voice, present tense, zero fluff words (*"It is worth noting that..."*, *"In the context of..."*).
   - Bold **anchor keywords** for fast eye scanning.
   - Pair with a **1-line Everyday Analogy** (`Analogy: Like putting student phone numbers in the Student table instead of repeating them on every exam-marks row`).
4. **Searchable Exam Vault (`<details>` Accordion)**
   - Holds the formal textbook definition, algebraic/SQL syntax, boundary exceptions, and viva questions so **students get both instant clarity AND full exam depth** without visual clutter. Because native `<details>` (and `hidden="until-found"`) remain discoverable via `Ctrl+F`, nothing is hidden from search.

### Concrete Before → After Example (DBMS)

**Source Textbook (10 dense lines):**
> "Boyce-Codd Normal Form (BCNF) is an advanced version of 3NF that was developed by Raymond F. Boyce and Edgar F. Codd to address certain anomalies not dealt with by 3NF as originally defined. A relation schema R is in BCNF with respect to a set F of functional dependencies if for all functional dependencies in F+ of the form X → Y, where X ⊆ R and Y ⊆ R, at least one of the following holds: X → Y is trivial (i.e., Y ⊆ X), or X is a superkey for schema R. In simpler terms, even if a table is in 3NF, anomalies can still arise if there are multiple overlapping candidate keys where a non-prime attribute or prime attribute determines part of another candidate key."

**Output in Liquid Study HTML (4 clean lines + Analogy + Exam Vault):**
- **Headline**: `BCNF ensures every determinant is a full superkey`
- **Core Idea**: *Whenever column X decides column Y (`X → Y`), X MUST be a superkey (uniquely identify the whole row).*
- **3–4 Simple Lines**:
  - 3NF still breaks if a table has **two overlapping candidate keys** and a non-superkey column controls part of a key.
  - **BCNF's strict rule**: For every functional dependency `X → Y`, either `X` is a **superkey** or it's trivial (`Y ⊆ X`).
  - Fix violations by **splitting** the dependent columns into their own clean table with `X` as its primary key.
- **Analogy**: *Every shortcut key in a spreadsheet must point back to a master ID—no hidden sub-bosses.*
- **Exam Vault (`<details>`)**: Formal `X → Y ∈ F⁺` superkey condition, Boyce & Codd origin note, and a concrete Student–Course–Instructor decomposition table.

---

## 4. Step 3 — Route Content by Knowledge Type

Match each concept to the best visual representation (Dual Coding: never text alone when a diagram clarifies the mechanism):

| Knowledge Type | Signal in Text | Required Visual / Interactive Element |
| --- | --- | --- |
| **Conceptual** ("What is X?") | Definitions, roles, types | Analogy card + highlighted keyword chips + Positive vs. Negative example |
| **Procedural** ("How does X work?") | Algorithms, transactions, normalization steps | Interactive **Step-by-Step Stepper** (`Step 1 → 2 → 3`) with Next/Prev + Before/After state |
| **Relational** ("How X connects to Y") | Architecture, ER models, network layers, pipelines | **Inline SVG Mechanism Diagram** with `[data-ref]` linked hover highlighting |
| **Comparative** ("X vs Y") | SQL vs NoSQL, 2NF vs 3NF, TCP vs UDP | Clean **2-column Comparison Matrix** or interactive tab switcher (max 4–5 criteria per table) |
| **Code / SQL / Formula** | Queries, syntax, equations | Styled **Monospace Code Card** with 1-click Copy + line-by-line plain-English annotations |
| **Misconception / Exam Trap** | Common student mistakes | Side-by-side `✗ Common Trap` vs `✓ Truth` contrast card + quiz question |

---

## 5. Step 4 — Handling Very Long Inputs (100 Lines to 100 Pages)

When the user supplies a massive chapter or multiple pasted documents:
1. **Do NOT truncate or summarize away late sections** ("etc.", "and so on" are banned).
2. **Modular Chunking Pass**:
   - First divide the source into logical **Learning Modules** (e.g., Module 1: Foundations, Module 2: Core Mechanics, Module 3: Deep Rules / Normal Forms, Module 4: Transactions & Practice).
   - Build the complete Topic Inventory Ledger across all pages/chunks first.
   - Generate dense, concise 4-line cards for every module in sequence, capping each module to **3–5 digestible cards** so cognitive load stays low while total chapter coverage stays 100%.
   - Use **progressive disclosure** (`<details>` Exam Vaults + tabbed sub-views) to keep a 100-page chapter's rendered scroll height crisp, fast, and scannable without overwhelming the student.
3. **Verify Coverage**: At the end of generation, ensure every module in the Topic Inventory Ledger has a matching section in the sticky TOC and Flashcard deck.
