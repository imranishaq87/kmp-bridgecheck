# Reproduction: KMP-07 and KMP-06

Run on 2026-12-24 on an **Intel** Mac. Nothing here validates Apple silicon or a physical device. These are throwaway test fixtures, not BridgeCheck code. Findings are in [the validation gate, section 11](../../validation-gate.md#11-reproduction-experiment).

## Environment

| Item | Version |
|---|---|
| Host | macOS 26.7.1, x86_64 (Intel i9) |
| Xcode / Swift | 26.1 (17B55) / 6.2.1 |
| Simulator | iOS SDK 26.1, iOS 18.3.1 runtime, iPhone 16 |
| JDK | 17.0.13 |
| Gradle | 8.14.9 |
| Kotlin | 2.4.21 (2.5.0 does not build on Intel hosts) |
| SQLDelight / SQLiter | 2.4.1 / 1.3.3 |
| Kotlin target | `iosX64` |

## Run it

```bash
GRADLE=/path/to/gradle-8.14.x/bin/gradle JAVA_HOME=/path/to/jdk-17 ./run.sh /tmp/bridgecheck-repro
```

- `make.py` writes both fixtures, including a minimal hand-written Xcode project.
- `run.sh` builds each variant with `xcodebuild`, which runs Gradle from a build phase, then launches the app on a temporary simulator that it deletes afterwards.
- A first run downloads Gradle dependencies and, if missing, the Kotlin/Native compiler. Set `GRADLE_USER_HOME` and `KONAN_DATA_DIR` to keep your own caches untouched.
- Set `SIM_RUNTIME` if the iOS 18.3 runtime is not installed.

The original run reused copy-on-write clones of existing Gradle and Konan caches. Only small libraries, including the SQLDelight 2.4.1 Gradle plugin, were downloaded into a temporary folder. No tool was installed.

## Results

Recorded in [summary.txt](summary.txt); key output in [log-excerpts.txt](log-excerpts.txt).

| Variant | Build | Launch |
|---|---|---|
| 07-static-debug, 07-static-release | **Fails**: 30 undefined `_sqlite3_*` symbols | - |
| 07-static-flag (`-lsqlite3`) | Succeeds | Works |
| 07-dynamic | Succeeds | Works |
| 07-swift-import (`import SQLite3`, no flag) | Succeeds | Works |
| 06-static-debug | Succeeds, 40 duplicate-symbol **warnings** | **Fails**: `runtime injected twice` |
| 06-static-release | Succeeds | Works |
| 06-dynamic-debug | Succeeds | Works |
| 06-no-cache | Succeeds | Works |
| 06-umbrella | Succeeds | Works |

## Disabling the cache

```kotlin
@file:OptIn(org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeCacheApi::class)

binaries.framework {
    disableNativeCache(version = DisableCacheInKotlinVersion.`2_4_21`, reason = "KT-42254")
}
```

**The version constant must match the compiler exactly.** A first attempt used `2_4_20` with Kotlin 2.4.21. Gradle still printed that the cache was disabled, but it was not: the framework was unchanged and the app still failed. That run is discarded; the results above are from a clean rerun.

## Limits

- Minimal fixtures: two tiny modules, no shared types between them.
- The hand-written project links Debug with Xcode defaults for a command-line target, not a full app template.
- `isStatic` is set from a Gradle property so one fixture can build both ways. A literal-only parser, as designed for BridgeCheck, would not read it.
- `run.sh` records the launch message, not the process exit status.
- The link **error** quoted in KT-42254 did not occur; only warnings did. The cause of that difference was not investigated.
- `07-static-flag` printed its result line twice; not investigated.
