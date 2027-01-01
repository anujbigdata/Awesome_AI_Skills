---
name: kotlin-mutation-testing
description: >-
  Run targeted mutation testing against Kotlin, Android, and KMP unit, integration, or UI tests:
  locate exercised production code, apply single-fault mutations, run scoped Gradle tests, restore
  via git checkout, and report survived mutants with concrete break vectors. Use when explicitly
  verifying test-suite strength or running mutation-worker passes.
metadata:
  author: "Anuj Singh (@AnujBigData)"
---

# Kotlin Mutation Testing (Android & KMP)

Verify that a test suite actually detects faults rather than merely executing lines. Each pass
plants one deliberate defect into production code, runs only the test class(es) targeting that
unit, verifies whether at least one test fails (**killed**) or all pass (**survived**), and
immediately restores the production file before moving on.

> **Why source-level mutation for KMP:** JVM bytecode mutators such as Pitest work on pure JVM and
> Android JVM suites, but they cannot mutate `commonMain` for Kotlin/Native (`iosSimulatorArm64Test`)
> or Compose Multiplatform UI tests. Source-level single-fault mutation works uniformly across KMP
> `commonMain`, Android, and JVM modules.

---

## Preconditions

Before modifying any production file:

1. **Clean working tree on target production files.** Run `git status --porcelain` on the files
   you plan to mutate. If any target production file has uncommitted edits, **stop** and ask the
   user to commit or stash first — restoring with `git checkout -- <file>` would otherwise wipe
   their work.
2. **Baseline tests pass.** Run the targeted test command once unmodified. Never mutate against a
   red baseline.
3. **Scoped execution.** Only mutate when running a targeted test class (`--tests <fqn>`). Use
   isolated git worktrees and separate `GRADLE_USER_HOME` directories when running parallel
   mutation workers (see `agents/mutation-worker.md`).

---

## Selecting the Gradle Test Task

Choose the narrowest task that executes the test class under evaluation:

| Test location / kind | Gradle command |
|---|---|
| KMP `commonTest` unit or `MockEngine` test | `./gradlew :<module>:testAndroidHostTest --tests <fqn>` (and optionally `:<module>:iosSimulatorArm64Test --tests <fqn>`) |
| Android-only `src/test` unit test | `./gradlew :<module>:testDebugUnitTest --tests <fqn>` |
| Pure Kotlin/JVM `src/test` | `./gradlew :<module>:test --tests <fqn>` |
| KMP / Android device integration or UI test (opt-in only) | `./gradlew :<module>:connectedAndroidDeviceTest -Pandroid.testInstrumentationRunnerArguments.class=<fqn>` |

When invoked inside an isolated `GRADLE_USER_HOME` worker, pass `--no-daemon` so throwaway Gradle
daemons are not left running after cleanup.

---

## Step 1 — Verify Clean State and Baseline

```bash
git status --porcelain
./gradlew :<module>:<testTask> --tests "<fully.qualified.TestClass>"
```

Confirm exit code `0` and that at least one test executed (watch out for `--tests` filters matching
zero tests).

---

## Step 2 — Locate Production Code Under Test

Read `<test_class>` and map the real production file(s) it exercises:

1. Inspect the instantiated subjects under test, called functions/extensions, and top-level helpers.
2. Include pure collaborators passed in directly (validators, normalizers, mappers, reducers).
3. Exclude test fakes, test builders, generated code (`Res`, `BuildConfig`, `BuildKonfig`, KSP
   outputs, `$$serializer`), and third-party libraries.

If a test file exercises more than ~3 production files, scope the mutation pass to the primary
unit under test unless the caller asked for a multi-class sweep.

---

## Step 3 — Enumerate Candidate Mutations

Read the target production file(s) and plan high-signal, single-fault mutations across branches,
boundaries, state updates, and error handling. Assign each a deterministic `mutation_id`
(`<OPERATOR>_<LINE>` or `<OPERATOR>_<N>`):

| `mutation_id` prefix | Operator | Example mutation |
|---|---|---|
| `COND_NEGATE` | Invert boolean condition | `if (a > b)` → `if (a <= b)` or `isBlank()` → `!isBlank()` |
| `BOUNDARY_SHIFT` | Off-by-one comparison / slice | `< max` → `<= max`, `index - 1` → `index`, `drop(1)` → `drop(0)` |
| `BOOLEAN_FLIP` | Flip flag or state transition | `isLoading = true` → `isLoading = false`, `&&` → `\|\|` |
| `RETURN_DEFAULT` | Replace return with empty/null/success | Return `emptyList()`, `null`, `""`, or `Result.Success(Unit)` |
| `ERROR_SWAP` | Return wrong error variant | `DataError.Network.UNAUTHORIZED` → `DataError.Network.UNKNOWN` |
| `ARITH_SWAP` | Swap arithmetic or sign | `+` → `-`, `*` → `/`, remove `.coerceAtLeast(0)` |
| `CALL_DROP` | Remove side-effect / guard call | Drop `ensureActive()`, `savedStateHandle[...] = ...`, or `dao.delete(...)` |
| `CONCURRENCY_DROP` | Drop lock / distinct / debounce | Remove `mutex.withLock`, `.distinctUntilChanged()`, or stale-response guard |

### Skip rules (do NOT plant these)

Skip mutations that cannot meaningfully be killed or risk runaway execution:

- **Equivalent mutants** — changes that produce identical observable behavior (e.g., mutating a
  local variable whose value is never read, changing `<=` to `<` when equality is impossible).
- **Logging, analytics text, or debug strings** — unless logging/formatting is explicitly part of
  the unit's contract.
- **Compiler-generated or boilerplate methods** — standard `toString()`, `hashCode()`, preview
  composables.
- **Infinite-loop / hang risk** — never mutate loop termination conditions in a way that creates an
  unbounded `while` loop without a timeout; prefer mutating loop body guards or off-by-one bounds.

Record skipped candidates briefly if helpful so the caller knows they were considered consciously.

---

## Step 4 — Mutate, Test, and Restore Loop

Execute **strictly one mutation at a time**. Never stack multiple un-reverted mutations:

1. **Apply one edit** to `<production_file>`.
2. **Run only the assigned test class(es):**
   - If compilation fails (for example, a return-type mismatch), immediately restore the file and
     skip/adjust that mutant rather than modifying tests or types.
3. **Record the outcome:**
   - **Killed (`killed: true`)**: at least one test failed on a behavioral assertion (not a compile
     error). Note which assertion caught it.
   - **Survived (`killed: false`)**: all tests in `<test_class>` still passed! Record the test
     name(s) that ran and **why the tests missed the fault**.
4. **Restore immediately:**
   ```bash
   git checkout -- <production_file>
   git status --porcelain <production_file>
   ```
   Confirm `git status --porcelain <production_file>` prints nothing before applying the next
   mutation.

> **Strict git safety:** only use `git status`, `git diff`, and `git checkout -- <file>` during the
> mutation loop. Never run `git commit`, `git reset --hard`, `git stash`, or branch/clean commands.

5. **Final safety check:** after all mutations finish, run `git status --porcelain` across the
   repository/worktree and confirm zero modified production files remain.

---

## Step 5 — Report Format

### Interactive / Direct Summary (for developers and test-hardening passes)

Group results by production file:

```markdown
## Mutation Report: `<TestClass>`

- **Target production file(s):** `path/to/Unit.kt`
- **Test command:** `./gradlew :<module>:<task> --tests <fqn>`
- **Score:** `X / Y` killed (`Z` survived, `S` skipped as equivalent/non-observable)

### Survived Mutations (Actionable Gaps)
1. **`BOUNDARY_SHIFT_42`** (`path/to/Unit.kt:42`) — changed `length <= 50` to `length < 50`
   - **Tests that passed:** `validates_title_within_limit`, `rejects_overlong_title`
   - **Why the test missed it:** No test exercises the exact `length == 50` boundary.
   - **Suggested break vector:** Add a boundary test with a 50-character string (and multi-codepoint emoji).

### Killed Mutations
- `COND_NEGATE_28` — killed by `rejects_blank_email`
- ...

### Cleanliness Check
- `git status --porcelain`: clean (`final_git_status_clean: true`)
```

### Structured JSON Output (when invoked by an orchestrator / `mutation-worker`)

When dispatched by a parallel mutation orchestrator, emit the exact JSON object expected by
`agents/mutation-worker.md` (`category`, `worktree_path`, `results[]` with `test_class`,
`production_file`, `mutations[]`, and `final_git_status_clean`).

---

## Closing the Loop

When a mutation survives:
- If it exposes a missing break vector in public behavior, add or sharpen a test in `<test_class>`
  and re-run `kotlin-mutation-testing` on the updated tests until killed.
- If the behavior is genuinely unobservable through the public API, either expose a meaningful
  state/result signal or remove the dead branch instead of loosening assertions.

---

## Checklist

- [ ] Verified `git status --porcelain` was clean on target production files before starting
- [ ] Verified baseline test suite passed unmodified
- [ ] Applied strictly one mutation at a time and skipped equivalent/hang-prone mutations
- [ ] Restored every mutated file via `git checkout -- <file>` and verified clean `git status` after each step
- [ ] Reported every survived mutation with which tests passed and **why the test missed it**
- [ ] Confirmed final `git status --porcelain` is completely clean
