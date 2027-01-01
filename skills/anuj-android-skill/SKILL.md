---
name: anuj-android-skill
description: >-
  Complete Anuj Android & Engineering Skill Pack (59 specialized modules + 6
  reviewer/worker agents) packaged behind a lightweight on-demand router. Use
  for Android, Kotlin Multiplatform (KMP), Jetpack Compose, MVI, navigation,
  Koin DI, Room/Ktor data layer, coroutines/flows, unit/integration/UI/mutation
  testing, JaCoCo coverage, Figma UI verification, React SPAs, Spring Boot
  Kotlin backends, UI/product design, ADRs, and code review or planning
  workflows.
metadata:
  author: Anuj Singh (@AnujBigData)
  version: "1.0.0"
  compatibility: Claude Code, Antigravity, Codex, Cursor, OpenCode, Gemini, Copilot
---

# Anuj Android Skill Pack — On-Demand Router

This single-install skill bundles all **59 engineering modules** and **6 reviewer/worker agents** from `Anuj Android Skills` using progressive disclosure. **Do not preload all modules.** Pick only the module(s) matching the user's task, read the corresponding `references/<module>/MODULE.md`, and follow its instructions.

## Path Resolution Rules

- **Module entrypoints:** `references/<module>/MODULE.md` (relative to this `SKILL.md` directory, referred to as `$SKILL_DIR`).
- **Module-local files:** When a module mentions `references/...`, `scripts/...`, `assets/...`, `evals/...`, or `decisions.md`, resolve those paths inside that module's directory: `$SKILL_DIR/references/<module>/...` (for example, `python3 "$SKILL_DIR/references/android-jvm-test-coverage/scripts/render_coverage.py"`).
- **Agents:** When a module (such as `review` or `kotlin-mutation-testing`) references `agents/<name>.md`, load `$SKILL_DIR/agents/<name>.md`.

---

## 1. Android & KMP Shared (12)

| Module | File | When to Read |
| --- | --- | --- |
| `compose-architecture` | [`references/compose-architecture/MODULE.md`](./references/compose-architecture/MODULE.md) | Screen state ownership, recomposition, stability, side effects, lazy layouts, deferred reads |
| `compose-components` | [`references/compose-components/MODULE.md`](./references/compose-components/MODULE.md) | Reusable non-root Compose components, slots, modifiers, icons, previews, accessibility, strings |
| `compose-navigation` | [`references/compose-navigation/MODULE.md`](./references/compose-navigation/MODULE.md) | Type-safe Compose Navigation routes, feature graphs, cross-feature callbacks, back/deep links |
| `compose-presentation-mvi` | [`references/compose-presentation-mvi/MODULE.md`](./references/compose-presentation-mvi/MODULE.md) | MVI State/Action/Event, ViewModel, Root/Screen split, `UiText`, `SavedStateHandle` |
| `compose-ui-testing` | [`references/compose-ui-testing/MODULE.md`](./references/compose-ui-testing/MODULE.md) | Device/simulator Compose UI tests, Robot pattern, E2E flows, Compose 1.11+ clock rules |
| `kotlin-data-layer` | [`references/kotlin-data-layer/MODULE.md`](./references/kotlin-data-layer/MODULE.md) | Data sources, repositories, DTOs, mappers, Room, Ktor `HttpClient`, safe calls, caching |
| `kotlin-di-koin` | [`references/kotlin-di-koin/MODULE.md`](./references/kotlin-di-koin/MODULE.md) | Koin DI modules, ViewModel/repository wiring, platform modules, Android & iOS startup |
| `kotlin-error-handling` | [`references/kotlin-error-handling/MODULE.md`](./references/kotlin-error-handling/MODULE.md) | `Result<T, E>`, `DataError`, `EmptyResult`, mapping helpers, exception translation |
| `kotlin-integration-testing` | [`references/kotlin-integration-testing/MODULE.md`](./references/kotlin-integration-testing/MODULE.md) | Integration tests with real repos/DAOs, Ktor `MockEngine`, in-memory Room, fake `Clock` |
| `kotlin-module-structure` | [`references/kotlin-module-structure/MODULE.md`](./references/kotlin-module-structure/MODULE.md) | Module layout, dependency rules, Gradle convention plugins, Gradle 9 KMP setup, catalogs |
| `kotlin-mutation-testing` | [`references/kotlin-mutation-testing/MODULE.md`](./references/kotlin-mutation-testing/MODULE.md) | Targeted mutation testing for Kotlin/Android/KMP with `agents/mutation-worker.md` |
| `kotlin-unit-testing` | [`references/kotlin-unit-testing/MODULE.md`](./references/kotlin-unit-testing/MODULE.md) | Adversarial unit tests, break-vector enumeration, `AssertK`, `Turbine`, hand-written fakes |

---

## 2. Android-Specific (9)

| Module | File | When to Read |
| --- | --- | --- |
| `android-background` | [`references/android-background/MODULE.md`](./references/android-background/MODULE.md) | WorkManager, expedited/periodic work, foreground services, Koin `WorkerFactory`, sync |
| `android-cli` | [`references/android-cli/MODULE.md`](./references/android-cli/MODULE.md) | `android` CLI for project creation, builds, SDK management, device interaction, diagnostics |
| `android-instrumentation-coverage` | [`references/android-instrumentation-coverage/MODULE.md`](./references/android-instrumentation-coverage/MODULE.md) | On-device `androidTest` / `androidDeviceTest` JaCoCo coverage reports via CLI |
| `android-jacoco-setup` | [`references/android-jacoco-setup/MODULE.md`](./references/android-jacoco-setup/MODULE.md) | Configure JaCoCo plugin, unit/instrumented coverage, and `build-logic` convention plugin |
| `android-jvm-test-coverage` | [`references/android-jvm-test-coverage/MODULE.md`](./references/android-jvm-test-coverage/MODULE.md) | Local JVM unit-test coverage reports from CLI without Android Studio |
| `android-preview-figma-verify` | [`references/android-preview-figma-verify/MODULE.md`](./references/android-preview-figma-verify/MODULE.md) | Compare a Compose `@Preview` against an exact Figma frame without a device |
| `android-ui-screenshot-verify` | [`references/android-ui-screenshot-verify/MODULE.md`](./references/android-ui-screenshot-verify/MODULE.md) | Visual comparison of a live Compose screen against Figma using annotated screenshots |
| `android-ui-verify` | [`references/android-ui-verify/MODULE.md`](./references/android-ui-verify/MODULE.md) | Structural UI verification against Figma/HTML mockups via UI Automator tree |
| `android-version-catalog` | [`references/android-version-catalog/MODULE.md`](./references/android-version-catalog/MODULE.md) | `libs.versions.toml` libraries, plugins, bundles, version lookups, convention plugins |

---

## 3. KMP-Specific & Kotlin Core (3)

| Module | File | When to Read |
| --- | --- | --- |
| `kmp-migration-analyzer` | [`references/kmp-migration-analyzer/MODULE.md`](./references/kmp-migration-analyzer/MODULE.md) | Ordered, batched Android-to-KMP migration plan with compile-and-run checkpoints (read-only) |
| `kotlin-coroutines` | [`references/kotlin-coroutines/MODULE.md`](./references/kotlin-coroutines/MODULE.md) | Structured concurrency, scopes, cancellation safety, dispatchers, parallel work, sync |
| `kotlin-flows` | [`references/kotlin-flows/MODULE.md`](./references/kotlin-flows/MODULE.md) | `StateFlow`, `SharedFlow`, `Channel`, operators, `stateIn`/`shareIn`, lifecycle collection |

---

## 4. React SPA (11)

| Module | File | When to Read |
| --- | --- | --- |
| `react-data-layer` | [`references/react-data-layer/MODULE.md`](./references/react-data-layer/MODULE.md) | Fetch HTTP client, validated env config, Zod DTO schemas, mappers, uploads, `AbortSignal` |
| `react-error-handling` | [`references/react-error-handling/MODULE.md`](./references/react-error-handling/MODULE.md) | `DataError`, HTTP/network/timeout/Zod mapping, route error/not-found handling |
| `react-integration-testing` | [`references/react-integration-testing/MODULE.md`](./references/react-integration-testing/MODULE.md) | Vitest, Testing Library, `user-event`, MSW screen/route tests, Playwright E2E |
| `react-presentation-mvi` | [`references/react-presentation-mvi/MODULE.md`](./references/react-presentation-mvi/MODULE.md) | Root/Screen split, `useReducer` + TanStack Query view-model hooks, React Hook Form + Zod |
| `react-project-structure` | [`references/react-project-structure/MODULE.md`](./references/react-project-structure/MODULE.md) | Vite + TypeScript feature folders, import boundaries, ESLint rules, npm choices |
| `react-routing` | [`references/react-routing/MODULE.md`](./references/react-routing/MODULE.md) | TanStack Router file routes, validated search params, loaders, auth guards, proxy |
| `react-screen-architecture` | [`references/react-screen-architecture/MODULE.md`](./references/react-screen-architecture/MODULE.md) | Re-render behavior, state placement, Suspense, lists, persistence, responsiveness, a11y |
| `react-security` | [`references/react-security/MODULE.md`](./references/react-security/MODULE.md) | In-memory access tokens, rotating refresh cookies, 401 retry, safe redirects, XSS/CSP |
| `react-server-state` | [`references/react-server-state/MODULE.md`](./references/react-server-state/MODULE.md) | TanStack Query v5: `QueryClient` defaults, query keys, mutations, optimistic updates |
| `react-ui-components` | [`references/react-ui-components/MODULE.md`](./references/react-ui-components/MODULE.md) | Tailwind v4 + design-system tokens, shadcn/Radix primitives, variants, i18n, a11y |
| `react-unit-testing` | [`references/react-unit-testing/MODULE.md`](./references/react-unit-testing/MODULE.md) | Adversarial Vitest unit tests, `it.each`, fake timers, optional Stryker mutation testing |

---

## 5. Spring Boot Kotlin (9)

| Module | File | When to Read |
| --- | --- | --- |
| `spring-api-layer` | [`references/spring-api-layer/MODULE.md`](./references/spring-api-layer/MODULE.md) | REST controllers, DTOs, Bean Validation, mappers, pagination, RFC 9457 `ProblemDetail` |
| `spring-di-configuration` | [`references/spring-di-configuration/MODULE.md`](./references/spring-di-configuration/MODULE.md) | Constructor injection, beans, immutable `@ConfigurationProperties`, profiles, `Clock` |
| `spring-integration-testing` | [`references/spring-integration-testing/MODULE.md`](./references/spring-integration-testing/MODULE.md) | Testcontainers Postgres, Flyway, `@DataJpaTest`, `@SpringBootTest`, WireMock, `RestTestClient` |
| `spring-module-structure` | [`references/spring-module-structure/MODULE.md`](./references/spring-module-structure/MODULE.md) | Modular-monolith business modules, layer boundaries, Gradle convention plugins |
| `spring-persistence-jpa` | [`references/spring-persistence-jpa/MODULE.md`](./references/spring-persistence-jpa/MODULE.md) | JPA entities, repositories, domain adapters, JPQL, fetch joins, keyset pagination, Flyway |
| `spring-rest-client` | [`references/spring-rest-client/MODULE.md`](./references/spring-rest-client/MODULE.md) | Declarative `@HttpExchange` clients, `RestClient` groups, timeouts, auth, retries |
| `spring-security` | [`references/spring-security/MODULE.md`](./references/spring-security/MODULE.md) | Stateless JWT, rotating refresh tokens, `SecurityFilterChain`, ownership checks, CORS |
| `spring-service-layer` | [`references/spring-service-layer/MODULE.md`](./references/spring-service-layer/MODULE.md) | Domain models/exceptions, transactions, auth checks, application events, scheduling |
| `spring-unit-testing` | [`references/spring-unit-testing/MODULE.md`](./references/spring-unit-testing/MODULE.md) | Adversarial JUnit 5 + AssertK unit tests, hand-written fakes, fake `Clock`, no Spring context |

---

## 6. Design & Planning (6)

| Module | File | When to Read |
| --- | --- | --- |
| `design` | [`references/design/MODULE.md`](./references/design/MODULE.md) | UI design interview, 3 visual directions, clickable HTML design system + `tokens.json` |
| `compose-adaptive-layouts` | [`references/compose-adaptive-layouts/MODULE.md`](./references/compose-adaptive-layouts/MODULE.md) | Adaptive Compose layouts for tablet, desktop, and landscape (`DeviceConfiguration`) |
| `project-breakdown` | [`references/project-breakdown/MODULE.md`](./references/project-breakdown/MODULE.md) | Dependency graph of session-sized work chunks with waves and interactive graph viewer |
| `careful-planning` | [`references/careful-planning/MODULE.md`](./references/careful-planning/MODULE.md) | Choice-based decision interview recorded in `decisions.md` before specs or planning |
| `architecture-decision-record` | [`references/architecture-decision-record/MODULE.md`](./references/architecture-decision-record/MODULE.md) | Capture hard-to-reverse technical decisions as MADR records under `docs/decisions` |
| `agent-onboarding` | [`references/agent-onboarding/MODULE.md`](./references/agent-onboarding/MODULE.md) | Durable onboarding docs for an unfamiliar codebase slice (glossary, decisions, nav map) |

---

## 7. Review & Workflow (9)

| Module | File | When to Read |
| --- | --- | --- |
| `review` | [`references/review/MODULE.md`](./references/review/MODULE.md) | Multi-agent diff/PR review (bug, simplicity, security + validator) |
| `issue` | [`references/issue/MODULE.md`](./references/issue/MODULE.md) | Classify, refine, deduplicate, and file structured issues in the connected tracker |
| `git-commit` | [`references/git-commit/MODULE.md`](./references/git-commit/MODULE.md) | Split pending git changes into atomic Conventional Commits (local only) |
| `handoff` | [`references/handoff/MODULE.md`](./references/handoff/MODULE.md) | Write or resume timestamped session handoff documents |
| `never-again` | [`references/never-again/MODULE.md`](./references/never-again/MODULE.md) | Turn code review feedback into automated checks/rules so mistakes cannot recur |
| `openspec-artifact-review` | [`references/openspec-artifact-review/MODULE.md`](./references/openspec-artifact-review/MODULE.md) | Multi-agent pre-implementation OpenSpec review (testability, security, assumptions, design) |
| `openspec-artifact-review-light` | [`references/openspec-artifact-review-light/MODULE.md`](./references/openspec-artifact-review-light/MODULE.md) | Faster single-session OpenSpec review across the same four passes |
| `speckit-parallelize-subagents` | [`references/speckit-parallelize-subagents/MODULE.md`](./references/speckit-parallelize-subagents/MODULE.md) | Execute Spec Kit `tasks.md` with parallel subagents in isolated git worktrees |
| `speckit-parallelize-agent-teams` | [`references/speckit-parallelize-agent-teams/MODULE.md`](./references/speckit-parallelize-agent-teams/MODULE.md) | Execute Spec Kit `tasks.md` with a shared-tree multi-agent team or swarm board |

---

## 8. Reviewer & Worker Agents (6)

| Agent | File | Role |
| --- | --- | --- |
| `bug-reviewer` | [`agents/bug-reviewer.md`](./agents/bug-reviewer.md) | Finds provable logic bugs in a diff |
| `security-reviewer` | [`agents/security-reviewer.md`](./agents/security-reviewer.md) | Finds security issues, behavior deviations, and missing security tests |
| `simplicity-reviewer` | [`agents/simplicity-reviewer.md`](./agents/simplicity-reviewer.md) | YAGNI review with concrete simpler alternatives |
| `issue-validator` | [`agents/issue-validator.md`](./agents/issue-validator.md) | Independently confirms or rejects one reviewer finding |
| `skip-checker` | [`agents/skip-checker.md`](./agents/skip-checker.md) | Decides whether a diff can skip review and whether it is security-relevant |
| `mutation-worker` | [`agents/mutation-worker.md`](./agents/mutation-worker.md) | Runs a mutation-testing pass in a throwaway worktree and reports survivors |
