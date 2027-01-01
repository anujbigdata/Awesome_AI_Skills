---
name: android-instrumentation-coverage
description: >-
  Measure on-device Android instrumented test coverage (androidTest / androidDeviceTest) using AGP
  and JaCoCo, and print a per-package and per-class Class/Method/Line/Branch report from the command
  line. Delegates missing Gradle coverage setup to android-jacoco-setup.
metadata:
  author: "Anuj Singh (@AnujBigData)"
---

# Android Instrumentation Test Coverage

Measure code coverage for Android instrumentation tests (`androidTest` in Android modules, or
`androidDeviceTest` when configured on KMP Android targets) and print an Android-Studio-style
module, package, and class table (`Class %`, `Method %`, `Line %`, `Branch %`).

Unlike `android-jvm-test-coverage` (which uses a non-invasive Gradle init script for host JVM
tests), **instrumented coverage requires AGP to instrument the debug APK** via
`enableAndroidTestCoverage = true` and execute tests on a connected Android device, emulator, or
Gradle Managed Device.

Let `SKILL_DIR` be this skill's directory.

---

## Run Heavy Gradle Output in a Sub-Agent When Supported

Running instrumented coverage builds the APK, installs both app and test APKs onto a device or
emulator, executes UI/Room tests, and emits verbose Gradle logs. When your agent runtime supports
sub-agents, dispatch the Gradle execution and XML rendering to a single sub-agent and have it
return only the rendered table(s) (or the exact `BUILD FAILED` / device error output).

If sub-agents are unavailable or you are already inside a sub-agent, run these steps directly.

---

## Step 0 — Device / Target Gate

Before running instrumented tests, check connected targets (unless using a Gradle Managed Device):

```bash
adb devices
```

- **0 devices connected** (and no Gradle Managed Device configured): stop and report: *"No Android
  device or emulator detected. Connect a device, start an emulator, or configure a Gradle Managed
  Device, then re-run."*
- **2+ devices connected**: stop and ask the user which serial to target (or require an explicit
  `ANDROID_SERIAL=<serial>`). Do not guess across multiple attached devices.
- **1 device connected**: proceed.

---

## Step 1 — Verify JaCoCo / AGP Coverage Setup

Check whether the target module already exposes an instrumented coverage report task:

```bash
./gradlew :<module>:tasks --all
```

Look for `createDebugAndroidTestCoverageReport` (or `create<Variant>AndroidTestCoverageReport`,
`createDebugCoverageReport` for combined unit + instrumented coverage, or a Managed Device task
such as `createManagedDeviceAndroidTestCoverageReport`).

- **If the coverage task exists:** continue to Step 2.
- **If the coverage task is missing:** the module does not yet have `enableAndroidTestCoverage =
  true` (and `jacoco` configured). Hand off to **`android-jacoco-setup`** (confirming build-file
  edits with the user first), verify the task now appears, then resume here at Step 2.

> **KMP module note:** Modules using `com.android.kotlin.multiplatform.library` must also enable
> device tests (`withDeviceTestBuilder { ... }`) in their KMP Android configuration before
> instrumentation tests can run.

---

## Step 2 — Run Instrumented Coverage

Run from the project root (where `gradlew` lives):

```bash
# Instrumented tests only (debug build type):
./gradlew :<module>:createDebugAndroidTestCoverageReport
```

If the user explicitly wants **combined** unit + instrumented coverage (and `enableUnitTestCoverage =
true` is also set):

```bash
./gradlew :<module>:createDebugCoverageReport
```

If running against a Gradle Managed Device (e.g. `pixel6Api35`):

```bash
./gradlew :<module>:pixel6Api35DebugAndroidTestCoverageReport
```

If multiple devices were connected and the user picked a serial, prefix the command with
`ANDROID_SERIAL=<serial>`.

---

## Step 3 — Locate and Render the JaCoCo XML

AGP writes the JaCoCo XML report under the module's `build/reports/coverage/` directory. Common
paths by AGP version and task:

- `<module-dir>/build/reports/coverage/androidTest/debug/connected/report.xml`
- `<module-dir>/build/reports/coverage/androidTest/debug/managedDevice/<device>/report.xml`
- `<module-dir>/build/reports/coverage/debug/report.xml` (combined unit + androidTest report)

Find the generated XML if the flavor/device folder differs:

```bash
find <module-dir>/build/reports/coverage -name "*.xml"
```

Render the table with the bundled script:

```bash
python3 "$SKILL_DIR/scripts/render_coverage.py" \
  "<path-to-report.xml>" \
  --module :<module>
```

Use `--package <substring>` (repeatable) to filter per-class rows to specific packages while keeping
the module total intact:

```bash
python3 "$SKILL_DIR/scripts/render_coverage.py" \
  "<path-to-report.xml>" \
  --module :<module> \
  --package com.example.feature.notes
```

---

## Presenting the Result

Reproduce the rendered table **verbatim** in a fenced code block so its columns stay aligned:

```text
MODULE :feature:notes  —  Class  86%  Method  79%  Line  74%  Branch  62%

  com.example.feature.notes.ui
    Class  86%  Method  79%  Line  74%  Branch  62%
      NoteListScreen                    Class 100%  Method  85%  Line  80%  Branch  67%
      NoteEditorScreen                  Class  75%  Method  72%  Line  68%  Branch  55%
```

Do not reformat into a Markdown table, reorder columns, or add commentary unless the user asked for
analysis. Also note the HTML report path (`.../connected/index.html`) if the user wants line-by-line
highlighting in a browser.

---

## Troubleshooting

| Symptom | Likely cause / Fix |
|---|---|
| `Task 'createDebugAndroidTestCoverageReport' not found` | `enableAndroidTestCoverage = true` is missing on `debug`, or it's a pure JVM/KMP-without-device-tests module. Run `android-jacoco-setup` first. |
| Empty XML / `no covered classes` | No tests ran under `src/androidTest` / `androidDeviceTest`, or `testInstrumentationRunner` failed to collect `.ec` files. Check `adb logcat` and verify `ANDROID_SERIAL`. |
| `ClassNotFoundException` or coverage `0%` on Android 14+ | JaCoCo version is too old for the target bytecode/JDK. Run `android-jacoco-setup` Step 1 to bump `jacoco` in `libs.versions.toml` to the latest release. |
| Package shows `n/a` for `Branch` | JaCoCo omits `BRANCH` counters when a class has no conditional branches (same behavior as Android Studio). |

---

## Checklist

- [ ] Confirmed target device (`adb devices`) or Gradle Managed Device
- [ ] Confirmed `createDebugAndroidTestCoverageReport` exists (or completed `android-jacoco-setup` first)
- [ ] Executed coverage report task and located generated `report.xml`
- [ ] Rendered table via `scripts/render_coverage.py` and preserved verbatim monospace output
