# Anuj's AI Agent Skills

A practical collection of **59 Agent Skills** and **6 reviewer/worker agents** for Android, Kotlin Multiplatform, React, Spring Boot, and AI-assisted software engineering workflows.

**Author & Maintainer:** [Anuj Singh](https://github.com/AnujBigData) · GitHub [@AnujBigData](https://github.com/AnujBigData)

---

## What's inside

| Pack | Skills | Focus |
|---|---:|---|
| Android & KMP shared | 12 | Compose, MVI, navigation, data layer, Koin, errors, testing, mutation testing, module structure |
| Android-specific | 9 | Background work, CLI, coverage (JVM & instrumented), UI verification, version catalogs |
| KMP-specific | 1 | Android → KMP migration analysis |
| React | 11 | Vite + TypeScript SPAs, routing, server state, security, testing |
| Spring Boot | 9 | Kotlin backends, JPA, security, REST clients, testing |
| Kotlin | 2 | Coroutines and Flows |
| Design & planning | 6 | Product design, adaptive layouts, project breakdown, ADRs, planning, onboarding |
| Review & workflow | 9 | Code review, tickets, commits, handoffs, OpenSpec review, Spec Kit parallelization |
| **Total** | **59** | |

Each skill lives in `skills/<name>/SKILL.md`, with supporting references, scripts, and assets alongside it. Six reviewer agents used by the review and mutation workflows live in `agents/`.

The Android and Kotlin Multiplatform variants of the core framework skills are merged into single **Android & KMP** skills: shared patterns are written once, with platform differences called out inline.

---

## Installation

These skills follow the open **Agent Skills** (`SKILL.md`) format and work across **Antigravity**, **Codex**, **OpenCode**, **Cursor**, **Claude Code**, and other compatible coding agents. Keep each folder name and `SKILL.md` file name intact — agents discover skills by folder path and `name` frontmatter.

### One-Command Online Install (`npx skills add`)

Install the entire pack (all 59 modules + 6 reviewer/worker agents) as a single progressive-disclosure router skill directly from GitHub:

```bash
# Install into the current project
npx skills add anujbigdata/Awesome_AI_Skills --skill anuj-android-skill

# Install globally (user-wide across all supported agents)
npx skills add anujbigdata/Awesome_AI_Skills --skill anuj-android-skill -g
```

You can also install individual skills from the repository root (for example `--skill compose-architecture` or `--skill 'android-*'`).

### Cross-agent (Codex, OpenCode, Antigravity, Cursor, Claude Code)

Many agents discover the shared `.agents/skills/` convention directly:

```bash
# Project-scoped (run inside your target project folder — commit with the repo)
mkdir -p .agents/skills
cp -r skills/* .agents/skills/

# Global (personal cross-agent skills directory across all projects)
mkdir -p ~/.agents/skills
cp -r skills/* ~/.agents/skills/
```

### Agent-specific locations

| Agent | Personal skills path | Project skills path | Agents / subagent prompts |
|---|---|---|---|
| **Antigravity** | `~/.gemini/antigravity/skills/` | `.agents/skills/` (or `.agent/skills/`) | Pass `agents/*.md` via subagent tools |
| **Codex** | `~/.agents/skills/` | `.agents/skills/` | Pass `agents/*.md` to subagent prompts |
| **OpenCode** | `~/.config/opencode/skills/` (or `~/.agents/skills/`) | `.opencode/skills/` (or `.agents/skills/`) | Pass `agents/*.md` via subagent prompts |
| **Cursor** | `~/.cursor/skills/` (or `~/.agents/skills/`) | `.cursor/skills/` (or `.agents/skills/`) | Pass `agents/*.md` via subagent prompts |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` | `~/.claude/agents/*.md` or `.claude/agents/*.md` |

Restart or reload your agent session after copying.

> **Portability note:** All language, framework, and workflow skills are written in tool-agnostic Markdown with built-in fallbacks (plain-text numbered questions when no interactive choice UI exists, sequential passes when subagents are unavailable, and explicit `git worktree` instructions when native worktree isolation is absent). `speckit-parallelize-agent-teams` targets runtimes with shared-board team/swarm coordination (such as Claude Code Agent Teams or Antigravity Swarm); all other runtimes can use `speckit-parallelize-subagents`.

---

## Skill catalog

### Android & KMP shared

| Skill | What it does |
|---|---|
| `compose-architecture` | Screen-level Compose architecture for Android and KMP: state ownership, recomposition, side effects, lazy layouts, deferred reads. |
| `compose-components` | Individual Compose components for Android and KMP: parameters, slots, design-system reuse, icons, previews, accessibility. |
| `compose-navigation` | Type-safe Compose Navigation for Android and KMP: routes, `SavedStateHandle.toRoute<T>()`, feature nav graphs, callbacks, and deep-link verification. |
| `compose-presentation-mvi` | MVI presentation layer for Android and KMP: State, Action, Event, ViewModel, Root/Screen split, UiText, process death. |
| `compose-ui-testing` | Compose UI tests on device/simulator (`runComposeUiTest`), Robot pattern, E2E flows, Compose 1.11+ clock rules, and opt-in Roborazzi/Paparazzi snapshot tests. |
| `kotlin-data-layer` | Data sources, repositories, DTOs, mappers, Room, Ktor client, safe calls, token storage, offline-first. |
| `kotlin-di-koin` | Koin modules, ViewModel and repository wiring, platform modules, Android and iOS startup. |
| `kotlin-error-handling` | `Result<T, E>`, `DataError`, `EmptyResult`, mapping helpers, exception-to-error translation. |
| `kotlin-integration-testing` | Integration tests with real repositories and DAOs, MockEngine, in-memory Room, fake Clock. |
| `kotlin-module-structure` | Module layout, dependency rules, Gradle convention plugins, Gradle 9 KMP setup, version catalogs. |
| `kotlin-mutation-testing` | Targeted source-level mutation testing for Android/KMP units: fault operators, safe `git checkout` restore, survived-mutant reports. |
| `kotlin-unit-testing` | Adversarial unit-testing methodology, break-vector enumeration, AssertK, Turbine, fakes, optional mutation testing. |

### Android-specific

| Skill | What it does |
|---|---|
| `android-background` | WorkManager, foreground services, work observation, Koin `WorkerFactory`, sync scheduling. |
| `android-cli` | Drives the `android` CLI: projects, SDK, device interaction, diagnostics. |
| `android-instrumentation-coverage` | Measures on-device `androidTest` / `androidDeviceTest` JaCoCo coverage and renders per-package/per-class tables. |
| `android-jacoco-setup` | Sets up JaCoCo unit and instrumented coverage on Gradle/Android projects. |
| `android-jvm-test-coverage` | Prints per-package/per-class JVM unit-test coverage reports from the command line. |
| `android-preview-figma-verify` | Compares a Compose `@Preview` with an exact Figma frame without a device. |
| `android-ui-screenshot-verify` | Visually compares a live Compose screen with Figma using annotated screenshots. |
| `android-ui-verify` | Structural verification against Figma/HTML mockups via the UI Automator tree. |
| `android-version-catalog` | `libs.versions.toml` management, version lookups, bundles, convention plugins. |

### KMP-specific

| Skill | What it does |
|---|---|
| `kmp-migration-analyzer` | Plans an Android → KMP migration as ordered batches with compile-and-run checkpoints (analysis only). |

### React

| Skill | What it does |
|---|---|
| `react-data-layer` | Fetch HTTP client, OpenAPI/Zod DTOs, env config, mappers, uploads, AbortSignal. |
| `react-error-handling` | `DataError`, HTTP error mapping, route errors, validation, error reporting. |
| `react-integration-testing` | Vitest + Testing Library, MSW handlers, Playwright E2E. |
| `react-presentation-mvi` | Root/Screen split, view-model hooks, reducers, React Hook Form + Zod. |
| `react-project-structure` | Vite + TypeScript feature layout, import boundaries, npm dependencies. |
| `react-routing` | TanStack Router file routes, validated search params, loaders, auth guards, hosting proxy. |
| `react-screen-architecture` | Re-renders, state placement, effects, Suspense, lists, responsiveness, animations. |
| `react-security` | Token handling and refresh, session storage, XSS, CSP, safe redirects, dependency hygiene. |
| `react-server-state` | TanStack Query v5: queries, mutations, query keys, invalidation, optimistic updates. |
| `react-ui-components` | Tailwind v4 + design-system components, shadcn/Radix, i18n, accessibility, previews. |
| `react-unit-testing` | Vitest unit tests, fake timers, edge cases, optional Stryker mutation testing. |

### Spring Boot

| Skill | What it does |
|---|---|
| `spring-api-layer` | Controllers, request/response DTOs, Bean Validation, ProblemDetail error contract. |
| `spring-di-configuration` | DI, `@ConfigurationProperties`, profiles, secrets, injected `Clock`, proxy pitfalls. |
| `spring-integration-testing` | Testcontainers Postgres, `@DataJpaTest`, WireMock, full-app E2E tests. |
| `spring-module-structure` | Modular monolith layout, dependency rules, Gradle convention plugins, version catalog. |
| `spring-persistence-jpa` | Entities, Spring Data repositories, Postgres, Flyway, JPQL, N+1, pagination, locking. |
| `spring-rest-client` | Declarative `@HttpExchange` clients, auth headers, error translation, retries. |
| `spring-security` | Stateless JWT, rotating refresh tokens, SecurityFilterChain, ownership checks, API keys. |
| `spring-service-layer` | Services, domain models, transactions, application events, scheduling, logging. |
| `spring-unit-testing` | JUnit 5 + AssertK, hand-written fakes, fake clock, no Spring context. |

### Kotlin

| Skill | What it does |
|---|---|
| `kotlin-coroutines` | Structured concurrency, cancellation safety, dispatchers, parallel work, synchronization. |
| `kotlin-flows` | StateFlow/SharedFlow/Channel, operators, `stateIn`/`shareIn`, lifecycle-aware collection. |

### Design & planning

| Skill | What it does |
|---|---|
| `design` | Three-phase product design workflow: interview → visual directions → interactive HTML design system + `tokens.json`. |
| `compose-adaptive-layouts` | Adaptive Compose layouts for tablet, desktop, and landscape across Android, KMP, and Compose Desktop. |
| `project-breakdown` | Turns a product vision into an ordered dependency graph of session-sized work chunks with a graph viewer. |
| `careful-planning` | Interview-driven decision tree that records settled decisions in `decisions.md`. |
| `architecture-decision-record` | Creates MADR-format ADRs under `docs/decisions`. |
| `agent-onboarding` | Produces scoped onboarding docs: glossary, decision records, and navigation map. |

### Review & workflow

| Skill | What it does |
|---|---|
| `review` | Diff review with bug, simplicity, and security reviewer agents plus independent validation; local or GitHub PR. |
| `issue` | Turns a rough idea, bug, or task into a structured ticket in the connected tracker. |
| `git-commit` | Splits pending changes into atomic Conventional Commits (local only). |
| `handoff` | Writes and resumes structured session handoff documents. |
| `never-again` | Turns code feedback into an automated check or rule that prevents recurrence. |
| `openspec-artifact-review` | Reviews one OpenSpec change with four independent reviewer sub-agents and writes `review.md`. |
| `openspec-artifact-review-light` | Single-session, faster variant of `openspec-artifact-review`. |
| `speckit-parallelize-subagents` | Runs a Spec Kit `tasks.md` with parallel sub-agents in git worktrees. |
| `speckit-parallelize-agent-teams` | Runs a Spec Kit `tasks.md` with a shared-tree multi-agent team/swarm board. |

### Agents

| Agent | Role |
|---|---|
| `bug-reviewer` | Finds provable logic bugs in a diff. |
| `security-reviewer` | Finds security issues, behavior deviations, and missing security tests. |
| `simplicity-reviewer` | YAGNI review with concrete simpler alternatives. |
| `issue-validator` | Independently confirms or rejects one reviewer finding. |
| `skip-checker` | Decides whether a diff can skip review and whether it is security-relevant. |
| `mutation-worker` | Runs a mutation-testing pass in a throwaway worktree and reports survivors. |

---

## Repository layout

```
.
├── agents/        # Reviewer agents used by review and mutation workflows
├── skills/        # One folder per skill: SKILL.md + optional references/, scripts/, assets/
├── LICENSE
└── README.md
```

---

## License & Credits

Released under the **MIT License** — see [LICENSE](LICENSE).

Copyright (c) 2026 Anuj Singh.

