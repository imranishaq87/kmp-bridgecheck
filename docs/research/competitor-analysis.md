# Competitor analysis

Checked 2026-12-24 with the GitHub API, package registries and official docs. Stars and dates are point-in-time.

See the [evidence catalog](evidence-catalog.md) for failure evidence and the [product scope](../product-scope.md) for the resulting decision. No tool was installed or run: this rests on documentation, source and repository metadata.

Labels: **[S]** = backed by the linked source. **[I]** = inference, not stated by a source.

## Verdict

- The broad idea ("a doctor for mobile/KMP toolchains") is **not** new. Environment checks, dependency hygiene, AGP upgrades and coroutine/Swift bridging are already served.
- The closest functional rival is not KDoctor. It is **Kushpawan/kmp-mobile-skills** (created 2026-10-22): a read-only, offline, tested Python toolchain-compatibility report plus a KMP build-failure triage catalogue. Any claim that "nobody does this" is false.
- Not found: a maintained, standalone, non-AI-packaged CLI that correlates Gradle, Xcode project and built Apple artifact in one deterministic, CI-friendly report. That gap looks real but **narrow**, and lack of a tool is not proof of demand.

## Supported platforms at a glance

| Tool | Runs on | Targets |
|---|---|---|
| kmp-mobile-skills report | Python 3.11+ | KMP Android and iOS project files |
| KDoctor | macOS only | KMP environment |
| KMP IDE plugin preflight | IntelliJ IDEA, Android Studio (macOS; Windows/Linux in recent versions) | KMP environment |
| Kotlin Gradle plugin diagnostics | Wherever Gradle runs; Apple checks need macOS (inference) | Kotlin and KMP builds |
| Swift export, SKIE, KMP-NativeCoroutines | Kotlin Apple builds (macOS) | Swift-facing Kotlin APIs |
| AGP Upgrade Assistant | Android Studio | Android Gradle builds |
| gradle-doctor, Build Scan, versions plugin | Gradle builds | JVM and Android |
| buildHealth | Gradle builds | JVM and Android; KMP limited to `jvm` and `androidLibrary` |
| rn-build-doctor | Node (npm) | React Native and Expo |
| CocoaPods, SwiftPM, lipo, vtool, xcodebuild | macOS (SwiftPM also Linux) | Apple builds |

## 1. Closest rivals

### Kushpawan/kmp-mobile-skills
- https://github.com/Kushpawan/kmp-mobile-skills | 19 stars, created 2026-10-22, last push 2026-12-04, release v0.2.0 (2026-12-04) [S]
- **Solves:** agent skills for KMP on Android and iOS. Relevant parts:
  - [`toolchain_report.py`](https://github.com/Kushpawan/kmp-mobile-skills/blob/main/skills/kmp-toolchain-upgrade/scripts/toolchain_report.py): reads version catalog, wrapper, `gradle.properties`, build scripts and CI workflows. Checks Kotlin, Gradle, AGP, Xcode, SKIE and KMP-NativeCoroutines pins. Severities, `--fail-on` exit code, optional `--detect` for Xcode/JDK. Its header says no network and never modifies files.
  - [`kmp-build-failure-triage`](https://github.com/Kushpawan/kmp-mobile-skills/blob/main/skills/kmp-build-failure-triage/SKILL.md): layer classification plus an error catalogue (undefined symbols, `No such module`, `PhaseScriptExecution`, sandboxing, AGP 9/10).
  - Skills for XCFramework distribution and SwiftUI interop.
- **Limitations:** rules are a dated snapshot (`RULES_DATE = 2026-12-03`), per its header [S]. Needs Python 3.11+ [S]. Triage is prose followed by an agent, so output is not deterministic [I]. The listed report inputs do not include `.xcodeproj` or built binaries [S, from the script header].
- **Overlap: high.** The script can be run without an AI agent.

### Kotlin/kdoctor (JetBrains incubator)
- https://github.com/Kotlin/kdoctor | 722 stars, 5 open issues+PRs, **not archived** [S]
- **Solves:** checks OS, JDK, Android Studio, Xcode, CocoaPods. `--all` adds a synthetic project build and a check of the local Gradle project. [README](https://github.com/Kotlin/kdoctor#readme)
- **Maintenance:** last release v1.1.0 (2023-11-01); last commit 2025-05-28, a compatibility-data update. Previous commits: 2024-11-22 and 2024-03-01 [S]. Homebrew does not mark it deprecated ([formula data](https://formulae.brew.sh/api/formula/kdoctor.json)). No official end-of-life notice. "Dormant" is an inference [I]; do not call it "deprecated".
- **Limitations:** macOS only [S, README]. The last entries of its [compatibility.json](https://github.com/Kotlin/kdoctor/blob/master/kdoctor/src/commonMain/resources/compatibility.json) stop at Xcode 16.3 / Kotlin 2.1.21 and Gradle 8.10, while the [Kotlin guide](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html) now lists Kotlin 2.5.0 with Xcode 27.0 [S].
- **Demand signal:** 63 Homebrew installs in 30 days, 227 in 90, 1,655 in 365 [S]. That is low for the best-known tool in this niche. Homebrew analytics are opt-out and exclude manual downloads, so treat it as a lower bound.
- **Overlap: high** on environment checks, partial on project compatibility.

### KMP IDE plugin preflight checks (JetBrains)
- https://kotlinlang.org/docs/multiplatform/quickstart.html
- **Solves:** the "Project Environment Preflight Checks" tool window opens automatically when a problem is detected; checks can be rerun and configured [S]. Added in plugin 0.9 (2025-05-19), covering Java, Android, Xcode and Gradle setup ([release notes](https://kotlinlang.org/docs/multiplatform/_llms/multiplatform-plugin-releases.txt)).
- **Platforms:** IntelliJ IDEA and Android Studio; macOS, plus Windows/Linux from 2025.2.2 / Otter 2025.2.1 [S].
- **Maintenance:** updated with each IDE release [S]. JetBrains is ending Swift-language IDE features in the plugin ([Oct 2026 post](https://blog.jetbrains.com/kotlin/2026/10/discontinuing-swift-language-ide-support-in-the-kotlin-multiplatform-plugin/); the page refused an automated fetch, so this rests on search extracts).
- **Limitations:** documented as an IDE tool window; No documented headless/CI mode [I]. It was not run, so its exact check list is unverified.
- **Overlap: high** on environment. This is the main reason not to build another environment doctor.

### wilfriedmbouenda/KMP-iOS-Build-Doctor
- https://github.com/wilfriedmbouenda/KMP-iOS-Build-Doctor | 0 stars, created 2026-04-28, last push 2026-05-30 [S]
- **Solves:** JetBrains IDE plugin inspecting Gradle setup, iOS targets, Kotlin/Native cache and DerivedData, then recommending link/clean/clear actions [S].
- **Limitations:** IDE only; recommendations centre on cleaning and rebuilding; README still describes a first Marketplace publish as pending [S].
- **Overlap: medium** in positioning, low in depth. Zero stars is weak evidence about demand, not proof.

### lassiecoder/rn-build-doctor
- https://github.com/lassiecoder/rn-build-doctor | 6 stars, created 2026-10-14, v0.1.11 (2026-11-30), 612 npm downloads 2026-11-23 to 12-22 [S]
- **Solves:** almost exactly BridgeCheck's method, for React Native/Expo: `scan`, `analyze <log>`, `report`; 82 deterministic rules, each with fixtures and a cited source; says "No supported diagnosis" instead of guessing [S].
- **Limitations:** only listed patterns are diagnosed; it does not run builds; redaction can miss secrets ([README](https://github.com/lassiecoder/rn-build-doctor#limitations)).
- **Overlap: high** in design and generic Android rules (JDK, AGP, Gradle, AAR metadata, duplicate classes); low on KMP. **Best design reference.**

## 2. Built-in Kotlin tooling

### Kotlin Gradle Plugin (KGP) diagnostics
- Source: [KotlinToolingDiagnostics.kt](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/plugin/diagnostics/KotlinToolingDiagnostics.kt). Roughly 140 diagnostic factories on `master` by pattern count; some may be unreleased.
- **Already covers [S]:**
  - Gradle too low, AGP too low (both fatal); Xcode newer than tested (warning)
  - User Script Sandboxing enabled (fatal, with fix)
  - Xcode architecture missing from Gradle targets (fatal, with fix)
  - Kotlin targets not linked to an Xcode app target; unknown framework build type
  - XCFramework / inner framework name mismatch
  - AGP 9 / new-DSL incompatibilities; Swift export module names and deployment target; SwiftPM import integration
- **Limitations:**
  - The file has a "too high" diagnostic for Xcode only. None exists there for Gradle or AGP above the tested range [S, source search].
  - Runs only once the plugin is applied and Gradle gets far enough; it cannot explain earlier failures, or Swift compile/link errors after the Kotlin step [I].
- **Overlap: very high.** Every proposed rule must be checked against this file first.

### Kotlin Swift export
- https://kotlinlang.org/docs/native-swift-export.html
- **Status:** the docs say **Beta**, needing Kotlin 2.5.0+, Xcode 16+, iOS/tvOS 18+, macOS 15+, watchOS 11+ [S]. The [roadmap](https://kotlinlang.org/docs/roadmap.html) (Aug 2026) still lists "from Alpha to Beta" as in focus; it predates 2.5.0.
- **Limitations [S]:** no Objective-C callers; projects relying on CocoaPods or lower deployment targets should keep Objective-C interop; do not link both interop modes into one Xcode target (two Kotlin runtimes).
- **Overlap: low now, strategic risk later.** It removes some interop problems, but adds migration mistakes that are checkable.

### Official agent skills
- [Kotlin/kotlin-agent-skills](https://github.com/Kotlin/kotlin-agent-skills): 1,190 stars, last push 2026-12-08. Includes AGP 9 migration, CocoaPods-to-SPM, Swift export migration, native build performance, and a Kotlin docs MCP server [S].
- [android/skills](https://github.com/android/skills): 11,138 stars, last push 2026-12-17. Includes `agp-9-upgrade` and `r8-analyzer` [S].
- **Overlap: high for "explain and fix"**, low for deterministic CI checks [I].

## 3. Swift interop libraries

### touchlab/SKIE
- https://github.com/touchlab/SKIE | 1,359 stars, release 0.10.16 (2026-11-10), last push 2026-12-15 [S]
- **Solves:** compiler plugin that improves the Swift API of Kotlin frameworks. It is a fixer, not a diagnostic.
- **Limitations:** works only with compatible Kotlin versions, and checks this at install time; docs state 2.0.0 to 2.4.10 ([intro](https://skie.touchlab.co/intro)). Kotlin 2.5.0 support was merged 2026-12-15 (#215) and 0.10.17 is on [Maven Central](https://repo1.maven.org/maven2/co/touchlab/skie/gradle-plugin/maven-metadata.xml) and tagged; GitHub's release list still ended at 0.10.16 and [#213](https://github.com/touchlab/SKIE/issues/213) tracks the request. Open failures: [#111](https://github.com/touchlab/SKIE/issues/111), [#208](https://github.com/touchlab/SKIE/issues/208). [Known issues](https://skie.touchlab.co/category/known-issues-and-limitations).
- **Overlap: low.** SKIE already reports an unsupported Kotlin version itself, so that rule adds only earlier warning.

### rickclephas/KMP-NativeCoroutines
- https://github.com/rickclephas/KMP-NativeCoroutines | 1,330 stars, v1.0.8 (2026-12-03) for Kotlin 2.5.0 [S]
- **Solves:** coroutine cancellation and `Flow` generics in Swift.
- **Limitations:** each release targets a specific Kotlin version ([table](https://github.com/rickclephas/KMP-NativeCoroutines#compatibility)); `NativeSuspend`/`NativeFlow` unsupported with Swift export ([SWIFT_EXPORT.md](https://github.com/rickclephas/KMP-NativeCoroutines/blob/master/SWIFT_EXPORT.md)); K2 issues [#188](https://github.com/rickclephas/KMP-NativeCoroutines/issues/188), [#214](https://github.com/rickclephas/KMP-NativeCoroutines/issues/214).
- **Overlap: low.** Kotlin/plugin and Gradle-plugin/Swift-package version mismatches are checkable.

### devnatan/xclense
- https://github.com/devnatan/xclense | 1 star, last push 2025-05-02 [S]
- Static analysis of KMP XCFrameworks for unused or overexposed APIs. Inactive for 19 months. **Overlap: medium** with any "API surface" feature.

## 4. Gradle and Android tools

| Tool | Facts [S] | Solves | Documented limitation | Overlap |
|---|---|---|---|---|
| [gradle-doctor](https://github.com/runningcode/gradle-doctor) | 813 stars; v0.12.0 (2025-08-21); last commit 2026-11-20 | Build speed, `JAVA_HOME`, GC, cache, Rosetta JDK ([docs](https://runningcode.github.io/gradle-doctor/)) | Must be applied as a plugin; possible `JAVA_HOME` false positive [#367](https://github.com/runningcode/gradle-doctor/issues/367); its feature list has no Xcode/KMP checks | Low: JDK only |
| [dependency-analysis](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) (`buildHealth`) | 2,205 stars; v3.21.0 (2026-11-27); pushed 2026-12-23 | Unused, misdeclared, transitive dependencies; duplicate classes | README limits KMP to `jvm` and `androidLibrary`; iOS request [#1783](https://github.com/autonomousapps/dependency-analysis-gradle-plugin/issues/1783) open. Dec 2026 commits and issues ([#2020](https://github.com/autonomousapps/dependency-analysis-gradle-plugin/issues/2020)) show native work under way | Low: do not compete |
| [gradle-versions-plugin](https://github.com/ben-manes/gradle-versions-plugin) | 4,090 stars; v0.67.0 (2026-10-31) | Newer versions of dependencies, plugins, Gradle | Reports newer versions, not joint compatibility of the set [I] | Low |
| [AGP Upgrade Assistant](https://developer.android.com/build/agp-upgrade-assistant) | Ships in Android Studio | Rewrites build files; knows AGP/Gradle and some third-party plugin requirements | No support for `buildSrc` constants or catalogs defined in settings files; may fail to upgrade cleanly | High on AGP/Gradle |
| [Build Scan / Develocity](https://docs.gradle.org/current/userguide/build_scans.html) | Free scans; commercial server | Deep record of a Gradle build | Sends build metadata to a service; the Xcode side is outside a Gradle scan [I] | Medium |
| [Gradle Problems API](https://docs.gradle.org/current/userguide/reporting_problems.html) | Built into Gradle | Structured problems, HTML report, Tooling API access | Only what plugins report [I] | An **input** for BridgeCheck |
| [Gemini in Android Studio](https://developer.android.com/studio/gemini/features) | Ships in Android Studio | "Fix with AI" on build and sync errors | IDE only; whether it handles Xcode-side failures is unverified | High on "explain this error" |
| [Android CLI](https://developer.android.com/tools/agents/android-cli) | Official CLI | SDK setup, build, run, APK analysis | Page describes no KMP/iOS diagnosis | Low |
| [bandlab/gradle-project-doctor](https://github.com/bandlab/gradle-project-doctor) | 12 stars; pushed 2026-12-17 | Module-structure rules | Architecture only | None |
| [skyhigh-16kb-doctor](https://github.com/sparrow007/skyhigh-16kb-doctor) | 48 stars; last push 2025-09-23 | 16 KB page size | At least 8 other small 16 KB checkers turned up in search | Skip this category |

## 5. Apple-side tools

- **`lipo`, `vtool`** (local man pages): show architectures, and Mach-O platform/build versions. They report facts for one file and do not judge fit with a Gradle or Xcode configuration [I]. **Use them; do not reimplement them.**
- **`xcodebuild`** (Xcode 26.1 help): `-showBuildSettings -json`, `-showdestinations`, `-checkFirstLaunchStatus`, `-resolvePackageDependencies`, `-create-xcframework`. Main data source, not a rival. Resolving packages writes to disk, which matters for a read-only promise [I].
- **SwiftPM** (https://github.com/swiftlang/swift-package-manager): `dump-package`, `describe`, `show-dependencies`, `diagnose-api-breaking-changes`. Open gaps: unhelpful binary-target error [#10077](https://github.com/swiftlang/swift-package-manager/issues/10077); `platforms` ignored with XCFrameworks [#6931](https://github.com/swiftlang/swift-package-manager/issues/6931); dynamic XCFramework fails on devices [#4514](https://github.com/swiftlang/swift-package-manager/issues/4514).
- **CocoaPods** (https://github.com/CocoaPods/CocoaPods): 14,829 stars, 1.17.0 (2026-07-06). [`pod lib lint`](https://guides.cocoapods.org/terminal/commands.html) validates podspecs. JetBrains publishes a CocoaPods-to-SPM skill, so new CocoaPods rules are a poor investment [I].
- **[XCLogParser](https://github.com/MobileNativeFoundation/XCLogParser)** (1,850 stars) and **[xcbeautify](https://github.com/cpisciotta/xcbeautify)** (1,567 stars): parse or format Xcode logs. Reuse ideas; do not rebuild.
- **[getsentry/MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP)**: 6,685 stars, pushed 2026-12-23. MCP server and CLI that lets agents build iOS/macOS projects.
- **[xcode-doctor](https://github.com/EhsanAzish80/xcode-doctor)**: 2 stars, pushed 2026-08-10. Read-only macOS app, nine checks (signing, entitlements, bundle IDs, deployment targets). Avoid signing.
- **Xcode 26.3** added agentic coding and an MCP bridge ([InfoQ](https://infoq.com/news/2026/02/xcode-26-3-agentic-coding)).

## 6. AI and log analysis

- [rnett/gradle-mcp](https://github.com/rnett/gradle-mcp): 71 stars, pushed 2026-12-24. Runs builds, inspects dependencies, publishes scans.
- [specter-mcp](https://github.com/abd3lraouf/specter-mcp): 1 star, last push 2025-12-21. Calls itself a "KMM Diagnostic & Execution Engine", but its tools are build/run/UI/crash.
- [splash-build-doctor](https://github.com/lookingforagirlfriend/splash-build-doctor): 0 stars, 2026-10-12. Browser-based regex analysis of Android logs.
- Research: a [2026 arXiv paper](https://arxiv.org/html/2510.08640v3) reports an 81.4% resolve rate for an agent with Gradle-specific tools on Android build repair (from a search extract; paper not read in full).

## 7. Design references

- **[flutter doctor](https://docs.flutter.dev/reference/flutter-cli)**: installed-tooling summary, `-v` detail. Copy the short status list. Flutter owns its toolchain; BridgeCheck does not, so its compatibility data will age faster [I].
- **[React Native `doctor` / `info`](https://github.com/react-native-community/cli/tree/main/packages/cli-doctor)**: 2,952 stars (CLI repo). Environment checks, optional fixes, and `info` for bug reports. An `info`-style redacted report is cheap and useful.
- **[expo-doctor](https://docs.expo.dev/develop/tools/)**: project-level checks, individually configurable. Closest to a project-aware, CI-friendly design.

## 8. Name check

- **Free:** npm `bridgecheck` and `bridge-check`, PyPI, Homebrew formula and cask (all 404); no Maven Central results. crates.io returned 403, so unverified.
- **GitHub:** at least seven unrelated repos named bridgeCheck/BridgeCheck/bridgecheck, all with 0 or 1 stars.
- **Closest conflict:** [icarus0605/BridgeCheck](https://github.com/icarus0605/BridgeCheck) (0 stars, 2026-10-23, live at bridgecheck.vercel.app) checks React/iOS/Android WebView **bridge** names. Same name, adjacent audience.
- **Commercial:** [BridgeCheck AR](https://www.capterra.com.au/software/1345623/BridgeCheck-AR), a bridge-inspection app.
- **Assessment:** usable, not distinctive, and "bridge" suggests WebView or React Native bridges. No trademark search was done.

## 9. Overlap matrix

F = full, P = partial, - = none found. Based on docs and source, not hands-on testing.

| Capability | KDoctor | IDE preflight | KGP | AGP Assistant | gradle-doctor | Build Scan | kmp-mobile-skills | IDE AI | rn-build-doctor |
|---|---|---|---|---|---|---|---|---|---|
| Machine setup (JDK, SDK, Xcode) | F | F | - | - | P | - | P | - | P |
| Kotlin/Gradle/AGP version fit | P (stale) | ? | P (too low only) | P | - | - | F | P | P (no KMP) |
| Kotlin/Xcode version fit | P (stale) | ? | F (too new) | - | - | - | F | ? | - |
| SKIE / NativeCoroutines version fit | - | ? | - | - | - | - | F | P | - |
| Xcode sandboxing / architecture | - | ? | F (during build) | - | - | - | P (prose) | ? | - |
| Built framework/XCFramework vs Xcode and Gradle | - | - | P | - | - | - | P (prose) | - | - |
| Dual interop modes / duplicate runtimes | - | - | ? | - | - | - | P (prose) | ? | - |
| Gradle log diagnosis | - | - | - | - | - | F | P (agent) | F | F |
| Xcode log diagnosis with KMP cause | - | - | - | - | - | - | P (agent) | ? | P (no KMP) |
| Works when Gradle will not configure | P | ? | - | P | - | P | F | F | F |
| Deterministic, CI exit code | P | - | P | - | P | - | P (report only) | - | F |

## 10. Remaining opportunities, ranked

1. **Artifact-to-project consistency (iOS).** Compare the built `.framework`/`.xcframework` (slices, platform, minimum OS, static/dynamic, module name) with Gradle targets and Xcode/SwiftPM settings. No tool found does this deterministically. *Risk:* needs macOS and a built artifact; KGP already covers missing architectures during a build.
2. **KMP-aware log explanation without AI.** Trace a generic Xcode failure (`PhaseScriptExecution`, `No such module`, undefined symbols) back to the first real Kotlin/Gradle cause, with quoted evidence and an honest "no diagnosis". *Risk:* IDE AI and agent skills do this informally, and log formats change.
3. **Static check when the build cannot start.** One cited report across Kotlin, Gradle, AGP, JDK, Xcode and interop plugins, including the *above-tested-range* cases KGP does not flag. *Risk:* `toolchain_report.py` already does most of this; data goes stale quickly.
4. **Swift export migration readiness.** Deployment targets, CocoaPods use, Objective-C callers, both interop modes in one target. *Risk:* KGP already checks deployment target and module names; JetBrains has a skill; Beta behaviour moves.
5. **Redacted, shareable diagnostic report** for issue trackers and CI. Useful as a feature, too thin as a product.

## 11. Where BridgeCheck would be redundant

- JDK, Android SDK, Xcode or CocoaPods installation checks: IDE preflight, KDoctor.
- Gradle/AGP too low, User Script Sandboxing, missing architecture, XCFramework naming: KGP, with fixes. Only worth detecting *before* a build or from a log.
- AGP upgrades: Upgrade Assistant plus two official AGP 9 skills.
- Unused dependencies and outdated versions: `buildHealth`, versions plugin.
- Build speed and caching: gradle-doctor, Build Scan.
- Better Swift APIs: SKIE, KMP-NativeCoroutines, Swift export.
- 16 KB page size and code signing: several existing tools.
- Pure Android or pure iOS projects: weak case. The value is at the boundary.

## 12. Recommended differentiation statement

> BridgeCheck explains why a Kotlin Multiplatform project fails at the Kotlin-Xcode boundary. It compares your Gradle configuration, Xcode project, built framework and build logs in one read-only, offline pass, and cites the evidence for every finding. When it has no supported diagnosis, it says so.

Supporting rules: narrow the audience from "Android, iOS and KMP" to **KMP teams shipping to iOS**; give every rule a source, a fixture and a "why KGP does not already tell you this" note; offer JSON output so agents can call it instead of competing with it.

Do not claim: "first", "only", "KDoctor is deprecated", or "no tool checks KMP compatibility".

## 13. Biggest reason it might fail

**Too few people may need a separate tool at the moment of failure.** They are already in an IDE with preflight checks and "Fix with AI", or in an agent with free KMP skills, and KGP keeps absorbing the best static checks. Adoption signals are weak: KDoctor shows 63 Homebrew installs in 30 days, and the new independent doctors mostly have 0 to 6 stars.

The second risk is maintenance: Kotlin, AGP and Xcode ranges change within weeks, and a stale compatibility tool gives confident wrong answers. KDoctor's data shows this decay.

**Suggested test before building much:** take 15 to 20 real failures from the evidence catalogue and compare KGP's own message, an IDE/agent answer, and BridgeCheck's proposed output. If BridgeCheck is not clearly better on roughly a third (proposed threshold), contribute rules to KGP or existing skills instead.

## 14. Gaps in this research

- No tool was installed or run; the matrix reflects docs and source.
- Repository search is keyword-based, so small or non-English projects may be missing. Three queries returned nothing at all, which does not prove absence.
- `?` cells are unknown, mainly for closed or undocumented behaviour (IDE preflight, IDE AI).
- The JetBrains October 2026 post, InfoQ article, arXiv paper and Capterra listing were seen only through search extracts.
- Other cited URLs returned HTTP 200 on 2026-12-24; InfoQ (405) and Capterra (403) refused the automated check.
