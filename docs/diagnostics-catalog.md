# Diagnostics catalog

Status: 2026-12-24. No diagnostic is implemented, and none is planned: the [validation gate](research/validation-gate.md) returned **NO-GO** and the owner accepted it. The release column shows the plan that was tested.

IDs such as KMP-07 refer to [the evidence catalog](research/evidence-catalog.md). IDs such as FX-02 refer to the fixtures in [the roadmap](implementation-roadmap.md#6-fixture-scenarios). Tool overlap is detailed in [the competitor analysis](research/competitor-analysis.md).

## 1. ID scheme

`BC-<AREA>-<NNN>`, for example `BC-KMP-001`.

| Area | Covers |
|---|---|
| `AND` | Android, Gradle, AGP and JDK |
| `IOS` | Xcode, XCFrameworks and built Apple artifacts |
| `KMP` | The boundary between a Gradle build and an Xcode project |
| `INT` | The Kotlin API as seen from Swift |

- An ID keeps its meaning forever. A retired ID is never reused.
- A rule may report several `variant` values (for example `missing-slice`). Variants are stable too.
- IDs below are reserved now. They become public promises when they first ship.
- The `BC-` prefix and three digits distinguish them from evidence IDs, which have no prefix and two digits.

## 2. Result statuses

| Status | Meaning | Allowed when |
|---|---|---|
| `FAILURE` | The defect was observed | A built artifact or build log contains it. Never from project text alone |
| `UNSUPPORTED` | An official source excludes this configuration | Both versions are known and a dated source excludes the pair. It may still happen to work |
| `WARNING` | The configuration matches a known failure pattern | Static evidence is complete enough to name the files, but no build was observed |
| `NOT_DETERMINABLE` | The rule applies but could not reach an answer | A value is hidden, a file is missing, or a version is newer than the data |
| `PASSED_STATIC_CHECK` | The specific pattern was looked for and not found | All required inputs were read |

Rules that do not apply (for example, no SQLDelight dependency) are listed by ID as not applicable. That is not a result status.

**A static pass never means the build is valid.** Reports with only passes must say: "No known problem pattern was found by the checks that ran. BridgeCheck did not build this project."

Confidence is separate from status:

| Confidence | Meaning |
|---|---|
| `high` | Read directly from a literal, an artifact or a log |
| `medium` | One documented default or one inference was needed |
| `low` | Several inferences. Shown only as `WARNING` or `NOT_DETERMINABLE` |

## 3. Summary

| ID | Name | Release | Best status it can reach | Evidence |
|---|---|---|---|---|
| BC-KMP-001 | Static framework without a SQLite linker flag | MVP | `WARNING` | KMP-07 |
| BC-KMP-002 | Several Kotlin frameworks in one app target | MVP | `WARNING` | KMP-06 |
| BC-KMP-003 | Toolchain outside the documented range | MVP | `UNSUPPORTED` | KMP-04 |
| BC-IOS-001 | XCFramework slice missing or mislabelled | MVP | `FAILURE` | IOS-01, IOS-02, IOS-03 |
| BC-IOS-002 | Embedded library missing from a built app | MVP | `FAILURE` | IOS-06, IOS-07, IOS-08 |
| BC-IOS-003 | Static archive inside `Frameworks/` | MVP | `FAILURE` | IOS-09 |
| BC-IOS-004 | Real cause behind "SDK is not supported by the compiler" | MVP | `FAILURE` | IOS-04, IOS-05 |
| BC-AND-001 | Gradle cannot run on the selected JDK | MVP | `UNSUPPORTED` | AND-01 |
| BC-AND-002 | AGP 9 built-in Kotlin conflicts | Not in MVP (gate) | `WARNING` | AND-08, AND-09 |
| BC-KMP-004 | Linker options dropped from a `.def` file | Later | `WARNING` | KMP-08 |
| BC-KMP-005 | Kotlin/Native host or target removed | Later | `UNSUPPORTED` | KMP-03 |
| BC-AND-003 | Kotlin metadata mismatch explained | Later | `FAILURE` | AND-06, AND-07 |
| BC-AND-004 | Misaligned `.so` mapped to its dependency | Later | `FAILURE` | AND-12, AND-13 |
| BC-IOS-005 | Same class in several embedded binaries | Later | `FAILURE` | IOS-10 |
| BC-INT-001 | Swift API names changed between two headers | Later | `WARNING` | INT-02 |
| BC-INT-002 | Public suspend function without `@Throws` | Later, opt-in | `WARNING` | INT-01 |

## 4. MVP diagnostics

"KGP" is the Kotlin Gradle plugin. Statements about it come from reading its diagnostics source at v2.5.0, not from a full code audit.

### BC-KMP-001: Static framework without a SQLite linker flag

| Field | Detail |
|---|---|
| Description | A static Kotlin framework uses SQLDelight's native driver, but the Xcode target does not link SQLite. The app link then fails with undefined `_sqlite3_*` symbols |
| Platforms | iOS targets of KMP projects. Runs on any OS |
| Detection | 1. Find `app.cash.sqldelight:native-driver` (or the older `com.squareup.sqldelight` group) in `build.gradle(.kts)` and `gradle/*.versions.toml`. 2. Find `isStatic = true` in the module that builds the framework. 3. Look for SQLite in `OTHER_LDFLAGS` in `project.pbxproj` and `.xcconfig`, in the target's Frameworks build phase, in the `Podfile` and in podspec `libraries` |
| Required evidence | The dependency, the `isStatic` line, and the app target's linker settings, each with file and line |
| Confidence | High when all three are literals. Medium when the driver reaches the framework through another project module |
| False positives | SQLite linked another way: `import SQLite3` in Swift, a package or pod that links it, or SQLCipher. Any of these lowers the result to `NOT_DETERMINABLE` |
| Remediation | Add `-lsqlite3` to Other Linker Flags of the app target. Do not suggest this for a missing `_sqlite3_load_extension`, which is a different problem |
| Fixture | FX-02 |
| Release | MVP |
| Evidence | KMP-07. Also [KT-74836](https://youtrack.jetbrains.com/issue/KT-74836) (open): linker options set in Gradle are not embedded in static output |
| Why existing tools do not cover it | SQLDelight documents it, but no check was found. KGP v2.5.0 has no diagnostic mentioning SQLite or `linkerOpts`. The linker names the symbols, the framework and the SQLiter library, not the Gradle setting behind the failure |

The static case is reported in comments on #5368 from September 2024, not in the issue as opened. It was [reproduced](research/reproductions/kmp-06-07/README.md) on 2026-12-24 with Kotlin 2.4.21 and SQLDelight 2.4.1 on an Intel simulator; **Kotlin 2.5.0, devices and Apple silicon are untested.** `import SQLite3` in Swift also links SQLite, so it must lower the result.

### BC-KMP-002: Several Kotlin frameworks in one app target

| Field | Detail |
|---|---|
| Description | One app target links two or more separately built Kotlin frameworks. Static debug builds can fail with duplicate symbols or `runtime injected twice`. Shared types also differ between frameworks |
| Platforms | iOS targets of KMP projects. Runs on any OS |
| Detection | 1. List modules with `binaries.framework`, `XCFramework` or a `cocoapods` framework block. 2. Find which are used by the same app target, through run scripts (`embedAndSignAppleFrameworkForXcode`), framework references, the `Podfile` or local packages. 3. Record `isStatic` and `kotlin.native.cacheKind` |
| Required evidence | Two module declarations and the two references from one target |
| Confidence | High when both references are explicit. Medium when a framework name is a default |
| False positives | Frameworks used by different targets; a module that declares a framework nobody consumes; two dynamic frameworks used on purpose. For dynamic frameworks, report only the shared-type limitation |
| Remediation | Build one umbrella framework that exports the modules. KT-42254's `kotlin.native.cacheKind=none` was removed in Kotlin 2.3.20; the replacement `disableNativeCache` DSL, with the constant matching the compiler version exactly, [worked on 2.4.21](research/reproductions/kmp-06-07/README.md#disabling-the-cache) at the cost of build time |
| Fixture | FX-03 |
| Release | MVP |
| Evidence | KMP-06 |
| Why existing tools do not cover it | No KGP diagnostic was found. The runtime message links to the issue but does not name the frameworks; the link error or warning does name them. On Xcode 26.1 the build succeeded with warnings and the app failed at launch |

### BC-KMP-003: Toolchain outside the documented range

| Field | Detail |
|---|---|
| Description | Compares Kotlin, Gradle, AGP and Xcode with the official Kotlin compatibility table, in one result |
| Platforms | All. The Xcode part needs macOS, or a version passed by the user |
| Detection | `gradle/wrapper/gradle-wrapper.properties`, `gradle/*.versions.toml`, `plugins {}` blocks, and `xcodebuild -version` |
| Required evidence | Each version with its source file, the table row used, its URL and the date it was read |
| Confidence | High for literals. AGP 9.0 to 9.5 can raise an older KGP silently, so the declared Kotlin version is then medium |
| False positives | Upper limits are soft. Above the maximum is `WARNING` ("untested"), never a failure. Only below the minimum is `UNSUPPORTED`. A version newer than the data is `NOT_DETERMINABLE` |
| Remediation | Name the nearest documented set that keeps the user's Xcode. Never edit versions |
| Fixture | FX-08 |
| Release | MVP |
| Evidence | KMP-04. Supporting: AND-02, KMP-03 |
| Why existing tools do not cover it | Mostly they do, in part. KGP reports Gradle and AGP that are too old and Xcode that is too new. It has no "too new" check for Gradle or AGP, and its Xcode message does not name a Kotlin version to move to. `toolchain_report.py` in kmp-mobile-skills already does much of this |

This rule has the highest overlap in the MVP. It stays because other rules need the same version data. It is not a selling point.

### BC-IOS-001: XCFramework slice missing or mislabelled

| Field | Detail |
|---|---|
| Description | An XCFramework lacks a slice the project needs, or its `Info.plist` disagrees with the binary |
| Platforms | iOS. The plist check runs on any OS; the binary check needs macOS |
| Detection | Read `*.xcframework/Info.plist` for `SupportedPlatform`, `SupportedPlatformVariant` and `SupportedArchitectures`. On macOS, run `otool -l` on each binary and read `LC_BUILD_VERSION` (platform 2 is iOS, 7 is iOS Simulator) |
| Required evidence | Path, slice list, and the platform found in the binary |
| Confidence | High |
| False positives | Device-only SDKs can be intentional, so a missing simulator slice is `WARNING`. A missing arm64 simulator slice does not affect Intel Macs. Old binaries may use `LC_VERSION_MIN_*`; if no platform is found, report `NOT_DETERMINABLE` |
| Remediation | Ask the vendor for an XCFramework with the missing slice, or rebuild it. For your own framework, name the missing Kotlin target |
| Statuses | `FAILURE` only when plist and binary disagree. Otherwise `WARNING` |
| Fixture | FX-04 |
| Release | MVP |
| Evidence | IOS-01 (failure class only: its binary was a plain `.framework`, which this detection does not read), IOS-02, IOS-03, EXP-1 |
| Why existing tools do not cover it | Xcode reports it during the build, one dependency at a time. `lipo` cannot tell device arm64 from simulator arm64 (EXP-1) |

### BC-IOS-002: Embedded library missing from a built app

| Field | Detail |
|---|---|
| Description | The app binary needs an `@rpath` library that is not in the bundle. The build succeeds and the app crashes at launch with `Library not loaded` |
| Platforms | iOS. Needs macOS and a built `.app` or `.xcarchive` supplied by the user |
| Detection | `otool -L` and `otool -l` on the main binary, embedded frameworks and extensions. Resolve each non-weak `@rpath`, `@executable_path` and `@loader_path` entry against the bundle, recursively |
| Required evidence | The binary, its load command, the run paths tried and the missing path |
| Confidence | High |
| False positives | Weak libraries, system and Swift runtime libraries, and extensions that use the host app's frameworks. All must be handled before release |
| Remediation | Embed the named framework in the app target. If it comes from a package used by another framework, add that package to the app target too. Xcode may not offer a package with only a binary target for embedding (IOS-06) |
| Fixture | FX-05 |
| Release | MVP |
| Evidence | IOS-06, IOS-07, IOS-08, EXP-4 |
| Why existing tools do not cover it | dyld reports it only at launch, sometimes only on a device. No tool found checks a bundle for this |

Whether IOS-06 still occurs on Xcode 26 is untested. IOS-07 reports the same symptom on Xcode 26.4 through Tuist.

### BC-IOS-003: Static archive inside `Frameworks/`

| Field | Detail |
|---|---|
| Description | A static framework was copied into the app bundle. App Store upload can reject it |
| Platforms | iOS. Needs a built `.app` or `.xcarchive`. Runs on any OS |
| Detection | Read the first bytes of each `Frameworks/*.framework` binary. `!<arch>` means a static archive |
| Required evidence | File path and the bytes found |
| Confidence | High for the thin archive case |
| False positives | Very low for the observation. The consequence depends on the distribution route, so the text must say "can be rejected". A universal file that wraps static archives needs its own fixture |
| Remediation | Set the framework to "Do Not Embed" in the app target |
| Fixture | FX-06 |
| Release | MVP, as a by-product of the BC-IOS-002 scan |
| Evidence | IOS-09, EXP-4 |
| Why existing tools do not cover it | App Store upload reports it late, as `unexpected Mach-O header code`, without naming the embed setting |

### BC-IOS-004: Real cause behind "SDK is not supported by the compiler"

| Field | Detail |
|---|---|
| Description | This message suggests a Swift version mismatch. Often the real error is an earlier one inside a `.swiftinterface` file |
| Platforms | iOS. Reads a log file the user supplies. Runs on any OS |
| Detection | Find `this SDK is not supported by the compiler`, then the first earlier `error:` whose path ends in `.swiftinterface` for the same module |
| Required evidence | Both log lines with line numbers |
| Confidence | High when both are present. Otherwise `NOT_DETERMINABLE` with "underlying error not found" |
| False positives | Interleaved logs from parallel builds. Match the module name before linking two lines |
| Remediation | Quote the real error first. Do not tell the user to rebuild with the same compiler unless the log shows it |
| Fixture | FX-07 |
| Release | MVP |
| Evidence | IOS-04, IOS-05, EXP-2 |
| Why existing tools do not cover it | The misleading text is still in Swift 6.2.1 (EXP-2). Log formatters reformat lines and do not link them. IDE assistants may explain it, but not deterministically |

There is deliberately no static "different Swift version" rule. EXP-2 showed that an older interface version alone is not a failure.

### BC-AND-001: Gradle cannot run on the selected JDK

| Field | Detail |
|---|---|
| Description | The wrapper's Gradle version does not support the JDK that will start it. The usual symptom is `Unsupported class file major version` |
| Platforms | Any Gradle project. Runs on any OS |
| Detection | Gradle version from `gradle-wrapper.properties`. JDK, in order: `gradle/gradle-daemon-jvm.properties`, `org.gradle.java.home` in project then user `gradle.properties`, `JAVA_HOME`, `java` on `PATH`. Read the version from the JDK's `release` file |
| Required evidence | Both versions, where the JDK was found, and the Gradle matrix row with its date |
| Confidence | High when a Gradle file in the project selects the JDK. Medium when it comes from `JAVA_HOME` or `PATH`, because an IDE may use another JDK |
| False positives | Gradle 8.14.4 reportedly works on Java 25 for some users, so report `UNSUPPORTED`, not "will fail". A toolchain JDK is not the JDK that runs Gradle |
| Remediation | Use a JDK in the supported range, or a Gradle version that supports the JDK. Mention daemon JVM criteria |
| Fixture | FX-01 |
| Release | MVP |
| Evidence | AND-01 |
| Why existing tools do not cover it | Gradle fails before any Gradle plugin can load, so KGP and Gradle Doctor cannot report it. IDEs show their own message, but a terminal or CI user does not see it |

## 5. Conditional: BC-AND-002, AGP 9 built-in Kotlin conflicts

| Field | Detail |
|---|---|
| Description | AGP 9 or newer is used with `org.jetbrains.kotlin.android`, `kotlin-kapt`, or KMP plus `com.android.library`/`application`, or with an old KSP |
| Platforms | Android and KMP. Runs on any OS |
| Detection | AGP and KSP versions, then plugin IDs in every build file. Respect `android.builtInKotlin` and `android.newDsl` in `gradle.properties` |
| Required evidence | AGP version and each plugin line |
| Confidence | High for literals, low with convention plugins |
| False positives | Opt-out flags; AGP raising KSP silently. The exact failing AGP and KSP pairs are **unresolved** |
| Remediation | Link to the official migration page and list every affected module |
| Fixture | FX-09 |
| Evidence | AND-08, AND-09 |
| Why existing tools do not cover it | **They largely do.** KGP v2.5.0 has clear messages with fixes for the main cases. The Upgrade Assistant and two official agent skills also cover it. What is left is a whole-repository list before upgrading, and projects on an older KGP |

It did not win in the [validation gate](research/validation-gate.md): current KGP already names the plugin, file, cause and fix. It does not enter the MVP.

## 6. Later diagnostics

| ID | Detection | Main false-positive risk | Remediation | Fixture | Why not already covered, and why later |
|---|---|---|---|---|---|
| BC-KMP-004 | In `.def` files, find `-l` or `-framework` after any other flag in `linkerOpts`, with `isStatic = true` | The library may be linked in Xcode already | Put `-l` and `-framework` first (inferred from the cause), or add the flag in Xcode | FX-10 | No KGP check found. JetBrains rates the likelihood low. First candidate after the MVP |
| BC-KMP-005 | Kotlin 2.5.0+ with an Intel Mac host, or `macosX64`, `watchosX64`, `tvosX64` targets | `iosX64` is **not** removed and must not be flagged | Use an Apple silicon host, or stay on an earlier Kotlin | Text fixture | KGP reports both during a build. Only a pre-upgrade check is new |
| BC-AND-003 | From a log: read the metadata versions, then say if the project or the build logic is behind | A version split in `buildSrc` is normal on its own | Raise Kotlin, pin the dependency, or change the build-logic Kotlin | Kotlin 2.1 project with a 2.3 library | The compiler does not say that build logic has its own Kotlin. Needs log parsing for Gradle |
| BC-AND-004 | Read ELF alignment from cached AARs and report the Maven coordinate | LOAD alignment alone is not enough; RELRO matters too | Upgrade the named dependency | Small ELF file in an AAR | Detection is well served by Google tools. Only attribution is new |
| BC-IOS-005 | Compare `nm -gU` class symbols across binaries in the app | Swift-only classes need different symbols | Link the dependency once | EXP-3, as a bundle | Only a runtime message exists. Evidence is moderate |
| BC-INT-001 | Compare `swift_name` values in two generated headers | Names that really end in `_` | Use `@ObjCName` | Two header files | No tool found compares them. Needs two built frameworks |
| BC-INT-002 | List public suspend functions without `@Throws` | Very high: throwing cannot be decided | Annotate or return a result type | One Kotlin file | No KGP check found. Opt-in only |

## 7. Rejected or deferred

| Candidate | Evidence | Decision | Reason |
|---|---|---|---|
| Environment doctor (JDK, SDK, Xcode installed) | - | Rejected | KDoctor and the IDE preflight checks cover it |
| Script sandboxing | KMP-01 | Rejected | KGP reports it as fatal, with the fix |
| Missing Xcode architecture | KMP-02 | Deferred | KGP covers it from 2.4.0. Older projects only |
| Custom configuration and "No such module" | KMP-05 | Deferred | A fix is in 2.5.20-Beta1. Review when 2.5.20 is stable |
| `embedAndSign` with pods | KMP-09 | Rejected | KGP covers it |
| Modules not exported to Swift | KMP-10 | Rejected | By design; intent cannot be known |
| AGP needs a newer Gradle | AND-02 | Rejected alone | AGP's message is clear. The version still appears in BC-KMP-003 |
| KSP and Compose Compiler version match | AND-03, AND-05 | Rejected | Clear messages, and both couplings are gone in current versions |
| JVM target mismatch | AND-04 | Rejected | KGP reports it |
| `compileSdk` too low | AND-10 | Rejected | `checkAarMetadata` covers the core |
| Duplicate stdlib classes | AND-11 | Deferred | Needs dependency resolution. Log explanation only |
| Partial NDK | AND-14 | Deferred | Cheap, but demand is only moderately supported |
| Explicit-module failures | IOS-11 | Deferred | Several causes; no precise rule yet |
| React Native prebuilt core | IOS-12 | Rejected | Outside the audience |
| Stale `binaryTarget` URL | IOS-13 | Deferred | One report; helps publishers, not consumers |
| SKIE or KMP-NativeCoroutines version map | INT-03 | Rejected | Both change with every Kotlin release, and SKIE reports it itself |
| Exhaustive enums, default arguments | INT-04, INT-05 | Rejected | SKIE and Swift export address them |
| Skipped suspend functions in Swift export | INT-06 | Deferred | One recent report; may simply be fixed |
| Code signing, checksums, build speed, unused dependencies | - | Rejected | Existing tools cover them |

## 8. Answers for every candidate

"Auto" means detectable without running a build. "Repro" is an assessment unless marked **run**.

| Evidence | Real? | Strength | Auto? | Repro? | Already solved? | Added value |
|---|---|---|---|---|---|---|
| AND-01 | Yes | Strong | Yes | Easy | Partly | High: works when Gradle cannot start |
| AND-02 | Yes | Moderate | Mostly | Easy | Yes | Low |
| AND-03 | Yes | Moderate | Yes | Easy | Mostly | Low, shrinking |
| AND-04 | Yes | Strong | Partly | Easy | Partly | Low to medium |
| AND-05 | Yes | Moderate | Yes | Easy | Yes | Low |
| AND-06 | Yes | Strong | No, needs log or cache | Easy | Partly | Medium to high, later |
| AND-07 | Yes | Moderate to strong | Partly | Easy | No tool found | Medium to high, later |
| AND-08 | Yes | Strong | Yes | Easy | Largely | Depends on the gate |
| AND-09 | Yes | Moderate to strong | Yes | Likely | Partly | Medium |
| AND-10 | Yes | Strong | Partly | Easy | Mostly | Low to medium |
| AND-11 | Yes | Strong | Partly | Easy | Partly | Low to medium |
| AND-12 | Yes | Strong | Partly | Easy | Yes | Low |
| AND-13 | Yes | Strong, one thread | From cache | Easy | Not attribution | Medium, later |
| AND-14 | Yes | Moderate | Yes | Easy | Partly | Medium to low |
| IOS-01 | Yes | Strong | Yes | **Run** (EXP-1) | Partly | Medium to high |
| IOS-02 | Yes | Moderate | Yes | As IOS-01 | No | Medium to high |
| IOS-03 | Yes, older Xcode | Strong then, weak now | Yes | Partly | Largely | Medium |
| IOS-04 | Yes | Strong | From a log | **Run** (EXP-2) | Message remains | High |
| IOS-05 | Yes | Strong symptom, unknown cause | From a log | Message only | No | High |
| IOS-06 | Yes | Strong recurrence | From a built app | Medium | Unconfirmed | High |
| IOS-07 | Yes | Moderate, one reporter | From a built app | Medium | No | High |
| IOS-08 | Yes | Strong symptom, unknown cause | From a built app | Class only | No | High |
| IOS-09 | Yes | Strong, older Xcode | From a built app | Easy | Likely historical | Medium |
| IOS-10 | Yes | Moderate | From a built app | **Run** (EXP-3) | Runtime message | Medium |
| IOS-11 | Yes | Strong recurrence | Partly | Medium | Partly | Unproven |
| IOS-12 | Yes | Strong | Partly | Hard | Closed | None for this audience |
| IOS-13 | Yes | One report | Partly | Easy | Partly | Low |
| KMP-01 | Yes | Strong | Yes | Easy | Yes | Low |
| KMP-02 | Yes | Strong | Mostly | Easy | Yes, 2.4.0+ | Low to medium |
| KMP-03 | Yes | Strong change, few reports | Yes | Easy | Mostly | Medium |
| KMP-04 | Yes | Strong | Yes | Medium | Partly | Medium |
| KMP-05 | Yes | Strong | Partly | Medium | Fixed in a beta | Falling |
| KMP-06 | Yes | Strong | Yes | Easy | No check found | High |
| KMP-07 | Yes | Strong to 2024 | Yes | Easy, not run | Documented only | High |
| KMP-08 | Yes | Moderate | Yes | Easy | No | Medium, niche |
| KMP-09 | Yes | Strong | Yes | Easy | Yes | Low |
| KMP-10 | By design | Moderate | Partly | Easy | Documented | Low |
| INT-01 | By design | Strong behaviour, few reports | Candidates only | Easy | No | Medium, noisy |
| INT-02 | Yes | Strong | From a header | Easy | Partly | Medium to high, later |
| INT-03 | Yes | Strong | Yes | Easy | Yes | Low |
| INT-04 | Limitation | Strong demand | Yes | Easy | Yes | Low |
| INT-05 | Limitation | Strong demand | Source only | Easy | By SKIE | Low |
| INT-06 | Yes | Moderate, one report | Yes | Easy | No | Short-lived |

Votes and comment counts show attention, not how common a problem is. No row claims a problem is widespread.
