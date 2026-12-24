# Product scope

Status: 2026-12-24. Nothing is implemented. The [validation gate](research/validation-gate.md) returned **NO-GO**: the added value described here was not demonstrated strongly enough to start building.

Related: [evidence catalog](research/evidence-catalog.md), [competitor analysis](research/competitor-analysis.md), [diagnostics catalog](diagnostics-catalog.md), [architecture](architecture.md), [roadmap](implementation-roadmap.md).

## Vision

BridgeCheck helps mobile developers detect, reproduce and understand integration problems across mobile toolchains and native boundaries. It is a standalone, read-only command-line tool that names the files involved, cites its evidence and says when it does not know.

## Problem statement

A mobile build or launch often fails where two tools meet, and the message names a symptom rather than the cause. Examples from the evidence catalog:

| Symptom | What is actually wrong | Evidence |
|---|---|---|
| Undefined `_sqlite3_*` symbols at app link | A static Kotlin framework does not carry the SQLite linker flag to Xcode | KMP-07 |
| `runtime injected twice` | One app links several separately built Kotlin frameworks | KMP-06 |
| Build passes, app crashes with `Library not loaded` | A dynamic library was not embedded | IOS-06, IOS-07, IOS-08 |
| `SDK is not supported by the compiler` | Often an unrelated error inside a `.swiftinterface` | IOS-04, IOS-05 |
| `Unsupported class file major version` | The Gradle version cannot run on the selected JDK | AND-01 |

These reports show that the problems are real and recur. They do **not** show how common they are.

## Target users

| Audience | MVP priority |
|---|---|
| Kotlin Multiplatform developers shipping to iOS, including iOS developers who consume a Kotlin framework | Primary |
| iOS developers integrating binary frameworks and packages | Served by the artifact and log rules |
| Android and Gradle developers | Served by a narrow set; most Android problems are already well explained by existing tools |
| CI maintainers for the above | JSON output and exit codes |

Narrowing the MVP to KMP teams shipping to iOS is a recommendation. The broader audience (Android, iOS and KMP) remains the product's scope, and the owner can overturn the narrowing.

## Goals

1. Find known integration failure patterns before a build, or explain them from a built app or a log.
2. Give every finding a stable ID, its evidence, a confidence level and an action.
3. Keep verified failures, warnings, unsupported configurations and unknowns clearly apart.
4. Work offline and deterministically, with no AI or API dependency.
5. Never change a user's project.
6. Say something the native tool's own message does not. A rule that cannot do this is not shipped.

## Non-goals

- Running or replacing Gradle, `xcodebuild`, Swift Package Manager or CocoaPods.
- Checking that the development machine is set up (KDoctor, IDE preflight checks).
- Upgrading dependencies, AGP or Kotlin, or applying any fix.
- Dependency hygiene, build speed, code signing or plain 16 KB page-size detection.
- Improving the Swift API of Kotlin code (SKIE, KMP-NativeCoroutines, Swift export).
- Claiming that a build is valid because static checks passed.
- An IDE plugin, a web service or telemetry.
- React Native and Flutter-specific integration rules.

## Initial platform support

| Area | Initial support |
|---|---|
| Host | macOS for all checks; Linux for text, plist and log checks. Windows is best effort |
| Runtime | Java 17 or newer |
| Project types | KMP with Gradle and Xcode; iOS apps and XCFrameworks; Gradle projects for the JDK check |
| Inputs | Project folder, optional built `.app` or `.xcarchive`, `.xcframework`, build log |

Details per rule are in [architecture, platform support](architecture.md#8-platform-support).

## Differentiation

> BridgeCheck explains why a Kotlin Multiplatform project fails at the Kotlin-Xcode boundary. It reads the Gradle configuration, the Xcode project, built artifacts and build logs without changing them, cites the evidence for every finding, and says when it has no supported diagnosis.

| Existing option | What it does well | What BridgeCheck adds |
|---|---|---|
| Kotlin Gradle plugin diagnostics | Sandboxing, architecture, version minimums, during a build | Cross-file checks on the Xcode side and artifacts; works without running Gradle |
| KDoctor, IDE preflight | Machine setup | Project and artifact analysis |
| Xcode, the linker, dyld | Report the failing symbol or file | The configuration behind it |
| `kmp-mobile-skills` | Offline version report and agent triage guides | Deterministic checks on Xcode project files and built binaries |
| IDE assistants and agents | Free-form explanation | Repeatable results with cited evidence, usable in CI |

The toolchain version check overlaps heavily with existing tools and is not a selling point. No claim of being first or only is made.

## Main product risk

Developers may not want a separate tool when the Kotlin plugin, Xcode, their IDE and free agent skills already help. The [validation gate](research/validation-gate.md) tested this before any production code was written. BridgeCheck beat the native information in 4 of 18 cases (6 needed), confirmed in only 1.

## Open decisions

- Whether to accept the KMP-first focus and milestone order.
- Licence.
- Final name. `BridgeCheck` is free on npm, PyPI and Homebrew, but several small projects use it, one of them in an adjacent area. No trademark search was done.
