# Evidence catalog

Collected and checked 2026-12-24, read-only, from public sources. See [competitor analysis](competitor-analysis.md) and the [diagnostics catalog](../diagnostics-catalog.md).

## How to read this

- Every numbered entry links one primary issue. GitHub and YouTrack identifiers were re-queried on 2026-12-24 and resolve with matching titles. Dates, states and counts are as returned that day.
- Supporting links inside an entry were not all read in full. Where only a title or search listing was seen, the entry usually says so, but not in every case.
- A root cause is stated only with its source (maintainer, docs, reporter or inference). "Unknown" means unknown.
- Comment and vote counts show attention, not prevalence. One report is not a widespread problem.
- Apart from the experiments in the last section and the [KMP-07 and KMP-06 reproduction](reproductions/kmp-06-07/README.md), **nothing was built or reproduced**. Reproducibility ratings are assessments.
- Android evidence is skewed towards React Native, Flutter, Expo and Capacitor users. Frequency for native Android and KMP teams is unproven.
- Version matrices change often. Re-check them before encoding any rule.

## Sources that could not be used

- Apple Developer Forums: every thread tried returned a bot-check page. None is cited as evidence.
- issuetracker.google.com: sign-in shell only, so issues referenced there are unverified.
- GitHub search was rate-limited at times; this is a targeted sample, not a census.
- Not evidenced: "module compiled with Swift X cannot be imported", privacy-manifest failures, generics-erasure failures, breakage caused by the CocoaPods trunk switch.

## Index

43 entries. Categories: **A** Android toolchain compatibility (Gradle, AGP, Kotlin, JDK, KSP, Compose); **B** Android dependency and native build failures; **C** iOS Xcode, Swift, framework, Swift Package and linker failures; **D** Kotlin Multiplatform framework generation and integration; **E** Kotlin-to-Swift API interoperability.

| ID | Cat | Source | Problem | Evidence | Value |
|---|---|---|---|---|---|
| AND-01 | A | [gradle/gradle#35111](https://github.com/gradle/gradle/issues/35111) | Gradle version cannot run on the installed JDK | Strong | High |
| AND-02 | A | [react/react-native#46047](https://github.com/react/react-native/issues/46047) | AGP needs a newer Gradle than the wrapper provides | Moderate | Low |
| AND-03 | A | [google/ksp#2619](https://github.com/google/ksp/issues/2619) | KSP version does not match Kotlin | Moderate | Low and shrinking |
| AND-04 | A | [expo/expo#33107](https://github.com/expo/expo/issues/33107) | Java and Kotlin/KSP tasks target different JVM versions | Strong | Medium-low |
| AND-05 | A | [stripe/stripe-react-native#1937](https://github.com/stripe/stripe-react-native/issues/1937) | Compose Compiler extension does not match Kotlin (pre-2.0) | Moderate | Low |
| AND-06 | A | [invertase/react-native-google-mobile-ads#863](https://github.com/invertase/react-native-google-mobile-ads/issues/863) | Library compiled with a newer Kotlin than the project | Strong | Medium-high |
| AND-07 | A | [google/dagger#4848](https://github.com/google/dagger/issues/4848) | Build logic uses Gradle's embedded Kotlin, not the project's | Moderate-strong | High |
| AND-08 | A | [ionic-team/capacitor-filesystem#79](https://github.com/ionic-team/capacitor-filesystem/issues/79) | AGP 9 built-in Kotlin conflicts with `kotlin-android` | Strong | High |
| AND-09 | A | [google/ksp#2729](https://github.com/google/ksp/issues/2729) | Older KSP does not work with AGP 9 built-in Kotlin | Moderate-strong | Medium-high |
| AND-10 | B | [Baseflow/flutter-permission-handler#1556](https://github.com/Baseflow/flutter-permission-handler/issues/1556) | Dependency requires a higher compileSdk than the project or AGP supports | Strong | Medium |
| AND-11 | B | [ionic-team/capacitor#7866](https://github.com/ionic-team/capacitor/issues/7866) | Duplicate Kotlin stdlib classes | Strong | Medium-low |
| AND-12 | B | [wonday/react-native-pdf#960](https://github.com/wonday/react-native-pdf/issues/960) | Prebuilt native library not 16 KB aligned | Strong | Medium |
| AND-13 | B | [googlesamples/mlkit#975](https://github.com/googlesamples/mlkit/issues/975) | 16 KB failure blamed on the wrong dependency | Strong | Medium-high |
| AND-14 | B | [software-mansion/react-native-reanimated#4715](https://github.com/software-mansion/react-native-reanimated/issues/4715) | Broken or partial NDK installation | Moderate | Medium |
| IOS-01 | C | [googlemaps/google-maps-ios-utils#355](https://github.com/googlemaps/google-maps-ios-utils/issues/355) | Vendor binary has no arm64 simulator slice (Google Maps) | Strong | Medium-High |
| IOS-02 | C | [googlesamples/mlkit#810](https://github.com/googlesamples/mlkit/issues/810) | Same gap, still open (ML Kit) | Moderate | Medium-High |
| IOS-03 | C | [swiftlang/swift-package-manager#4388](https://github.com/swiftlang/swift-package-manager/issues/4388) | Binary target pulled into a platform it has no slice for | Strong | Medium |
| IOS-04 | C | [airbnb/lottie-ios#1963](https://github.com/airbnb/lottie-ios/issues/1963) | Misleading "SDK is not supported by the compiler" (Lottie) | Strong | High |
| IOS-05 | C | [firebase/firebase-ios-sdk#11947](https://github.com/firebase/firebase-ios-sdk/issues/11947) | Same message, Firebase zip XCFrameworks | Strong | High |
| IOS-06 | C | [swiftlang/swift-package-manager#6069](https://github.com/swiftlang/swift-package-manager/issues/6069) | Dynamic XCFramework from a binary-only package is not embedded | Strong | High |
| IOS-07 | C | [tuist/tuist#10296](https://github.com/tuist/tuist/issues/10296) | Tuist links but does not embed a dynamic XCFramework | Moderate | High |
| IOS-08 | C | [meta/facebook-ios-sdk#2121](https://github.com/meta/facebook-ios-sdk/issues/2121) | Library not loaded after a CocoaPods SDK upgrade (Facebook) | Strong | High |
| IOS-09 | C | [firebase/firebase-ios-sdk#6472](https://github.com/firebase/firebase-ios-sdk/issues/6472) | Static frameworks wrongly embedded in the app | Strong | Medium |
| IOS-10 | C | [swiftlang/swift-package-manager#4414](https://github.com/swiftlang/swift-package-manager/issues/4414) | Dependency duplicated inside a binary framework and the app | Moderate | Medium-High |
| IOS-11 | C | [Tencent/wcdb#1467](https://github.com/Tencent/wcdb/issues/1467) | Xcode 26 explicit modules expose private-module problems | Strong | Medium |
| IOS-12 | C | [invertase/react-native-firebase#8883](https://github.com/invertase/react-native-firebase/issues/8883) | Prebuilt React Native core vs RNFirebase pods | Strong | Low |
| IOS-13 | C | [holzschu/ios_system#173](https://github.com/holzschu/ios_system/issues/173) | binaryTarget URL/checksum drifts from the release | Strong | Low-Medium |
| KMP-01 | D | [KT-62745](https://youtrack.jetbrains.com/issue/KT-62745) | User script sandboxing breaks embedAndSign | Strong | Low to medium |
| KMP-02 | D | [KT-50616](https://youtrack.jetbrains.com/issue/KT-50616) | Xcode asks for an architecture with no Kotlin target | Strong | Medium |
| KMP-03 | D | [KT-84955](https://youtrack.jetbrains.com/issue/KT-84955) | x86_64 Apple targets and Intel hosts dropped | Strong | Medium |
| KMP-04 | D | [KT-76460](https://youtrack.jetbrains.com/issue/KT-76460) | Xcode newer than Kotlin supports | Strong | High |
| KMP-05 | D | [KT-73631](https://youtrack.jetbrains.com/issue/KT-73631) | "No such module" in the editor although the build succeeds | Strong | Medium to high |
| KMP-06 | D | [KT-42254](https://youtrack.jetbrains.com/issue/KT-42254) | Several Kotlin frameworks in one app | Strong | High |
| KMP-07 | D | [sqldelight/sqldelight#5368](https://github.com/sqldelight/sqldelight/issues/5368) | Missing `-lsqlite3` with a static framework | Strong | High |
| KMP-08 | D | [KT-85865](https://youtrack.jetbrains.com/issue/KT-85865) | Static output drops linker options from `.def` files | Moderate | Medium |
| KMP-09 | D | [KT-64096](https://youtrack.jetbrains.com/issue/KT-64096) | embedAndSign used with CocoaPods dependencies | Strong | Low |
| KMP-10 | D | [KT-69391](https://youtrack.jetbrains.com/issue/KT-69391) | Transitive modules missing from the Swift API | Moderate | Low to medium |
| INT-01 | E | [KT-75100](https://youtrack.jetbrains.com/issue/KT-75100) | Missing `@Throws` terminates the app | Strong | Medium |
| INT-02 | E | [KT-48072](https://youtrack.jetbrains.com/issue/KT-48072) | Trailing underscores from name collisions | Strong | Medium to high |
| INT-03 | E | [touchlab/SKIE#142](https://github.com/touchlab/SKIE/issues/142) | Coroutine-interop plugin does not support the Kotlin version | Strong | Medium |
| INT-04 | E | [KT-48068](https://youtrack.jetbrains.com/issue/KT-48068) | Enums and sealed classes are not exhaustive in Swift | Strong | Low |
| INT-05 | E | [KT-38685](https://youtrack.jetbrains.com/issue/KT-38685) | Default arguments are lost | Strong | Low |
| INT-06 | E | [KT-92018](https://youtrack.jetbrains.com/issue/KT-92018) | Swift export silently omits suspend functions | Moderate | Medium, may be short-lived |

## A. Android toolchain compatibility (Gradle, AGP, Kotlin, JDK, KSP, Compose)

### AND-01: Gradle version cannot run on the installed JDK
- **Source:** https://github.com/gradle/gradle/issues/35111 (gradle/gradle#35111), "Support Java 25 on Gradle 8"
- **State:** closed (not_planned); created 2025-09-24, closed 2026-01-23; 13 comments, 16 reactions
- **Versions:** Gradle 8.14.3, Java 25
- **Symptom:** `Unsupported class file major version 69`
- **Root cause:** Supported. The Gradle matrix lists Java 25 for running Gradle only from 9.1.0. A Gradle member *assumed* the Groovy DSL was the cause; a member later said full Java 25 support in 8.x was declined, with 8.14.4 shipping "improvements".
- **Workaround:** Run Gradle on an older JDK and use a toolchain for Java 25, or upgrade Gradle.
- **Already solved?** Partly. The message names neither the JDK nor the fix. Gradle's Daemon JVM criteria (`gradle/gradle-daemon-jvm.properties`) prevent it where adopted. IntelliJ/Android Studio show their own message, which has itself been wrong (gradle/gradle#27272, Java 21 + Gradle 8.5).
- **Evidence:** **Strong.** Official matrix plus separate reports for other pairs: gradle/gradle#27665 (major 65, 8.1.1 in the cache path), #30268 (66), #33201 (68), react/react-native#34822 (62).
- **Reproducible:** Yes, easily. Empty Gradle 8.14.3 project + JDK 25; no Android SDK needed.
- **Static detection:** Yes. `gradle/wrapper/gradle-wrapper.properties`, `gradle/gradle-daemon-jvm.properties`, `org.gradle.java.home` in project/user `gradle.properties`, plus `JAVA_HOME`/`java -version`. The IDE may use a different JDK from the terminal.
- **BridgeCheck value:** **High.** It fails before any Gradle plugin can run, so an external CLI has a structural advantage. False-positive risk: 8.14.4 + Java 25 reportedly works for some users though the matrix does not list it; report as "unsupported", not "will fail".

### AND-02: AGP needs a newer Gradle than the wrapper provides
- **Source:** https://github.com/react/react-native/issues/46047 (react/react-native#46047), "Minimum supported Gradle version is 8.7. Current version is 8.6. RN 0.74.3"
- **State:** closed (completed); created 2024-08-15, closed 2024-08-19; 32 comments, 4 reactions
- **Versions:** React Native 0.74.3, Gradle 8.6. AGP version not stated in the text read.
- **Symptom:** `Minimum supported Gradle version is 8.7. Current version is 8.6.`
- **Root cause:** AGP's own version check (visible in the error). *Why* AGP changed under the reporter is unknown; a contributor could not reproduce it.
- **Workaround:** Edit `distributionUrl`. One commenter said Gradle 8.7 then broke RN autolinking.
- **Already solved?** **Yes.** The error names the minimum, the current version and the file to edit. AGP Upgrade Assistant also covers it.
- **Evidence:** **Moderate.** Active thread and an official table, but the trigger is unexplained.
- **Reproducible:** Yes. AGP 8.5+ with Gradle 8.6; needs an Android SDK only if it gets past configuration.
- **Static detection:** Yes when AGP is a literal or in `libs.versions.toml`; not when it comes from a framework plugin or convention build.
- **BridgeCheck value:** **Low alone.** Useful only inside a combined matrix check that proposes one version set satisfying AGP, KGP, Gradle and JDK together.

### AND-03: KSP version does not match Kotlin
- **Source:** https://github.com/google/ksp/issues/2619 (google/ksp#2619), "ksp-2.2.0-2.0.2 is too old for kotlin-2.2.20. Please upgrade ksp or downgrade kotlin-gradle-plugin to 2.2.0."
- **State:** closed (completed); created and closed 2025-09-28; 4 comments, 0 reactions
- **Versions:** KSP 2.2.0-2.0.2, Kotlin 2.2.20
- **Symptom:** `ksp-2.2.0-2.0.2 is too old for kotlin-2.2.20`
- **Root cause:** Supported by the message and by the KSP 2.3.0 release notes, which describe the old `<kotlin>-<ksp>` scheme as tied to the compiler version.
- **Workaround:** A user suggested 2.2.20-2.0.3 (confirmed by another user).
- **Already solved?** **Mostly.** The message is clear, and KSP >= 2.3.0 is no longer tied to the Kotlin version (https://github.com/google/ksp/releases/tag/2.3.0, 2025-10-22).
- **Evidence:** **Moderate.** Related: google/ksp#2385 (2.1.20-RC-1.0.31 vs 2.1.20; the reporter saw a *warning* and builds passed) and #1445 (2023, not read in detail).
- **Reproducible:** Yes. Small Kotlin/JVM project with one processor.
- **Static detection:** Yes. Compare the prefix in `libs.versions.toml`/`plugins {}`. Must not be applied to KSP >= 2.3.0.
- **BridgeCheck value:** **Low and shrinking.** Legacy rule only.

### AND-04: Java and Kotlin/KSP tasks target different JVM versions
- **Source:** https://github.com/expo/expo/issues/33107 (expo/expo#33107), "[SDK52] [expo-updates] android build failure: Inconsistent JVM-target compatibility detected for tasks 'compileDebugJavaWithJavac' (17) and 'kspDebugKotlin' (21)."
- **State:** closed (completed); created 2024-11-20, closed 2024-11-21; 17 comments, 5 reactions
- **Versions:** Expo 52.0.8, React Native 0.76.2, Android Studio 2024.2
- **Symptom:** `Inconsistent JVM-target compatibility detected`
- **Root cause:** Mechanism confirmed by Kotlin docs: KGP compares `jvmTarget` with `targetCompatibility` and errors by default on Gradle 8+. Here a contributor pointed to Android Studio's default JDK 21 and to expo-updates moving from kapt to KSP.
- **Workaround:** Run on JDK 17, or `jvmToolchain(...)`. A user reported expo-updates 0.26.9 fixed it.
- **Already solved?** Partly. KGP names both tasks and targets and links a toolchain page. It does not say *which module or JDK* caused the drift. Built-in Kotlin (AGP 9) defaults `jvmTarget` to `targetCompatibility`, which removes a common cause.
- **Evidence:** **Strong** as a recurring class: google/ksp#1288 (26 comments, 22 reactions; contributor said fixed in 1.9.0-1.0.12), florent37/Flutter-AssetsAudioPlayer#846, jonataslaw/VideoCompress#255, sidlatau/flutter_document_picker#49.
- **Reproducible:** Yes. Module with Java 1.8 `compileOptions` and `jvmTarget = 17`.
- **Static detection:** Partial. Literal values in build files are readable; convention plugins, defaults and third-party modules are not.
- **BridgeCheck value:** **Medium-low.** Explaining the source JDK is useful; detecting the mismatch duplicates KGP.

### AND-05: Compose Compiler extension does not match Kotlin (pre-2.0)
- **Source:** https://github.com/stripe/stripe-react-native/issues/1937 (stripe/stripe-react-native#1937), "@stripe/stripe-react-native build fails with Kotlin 1.8.0 – Incompatible with Compose Compiler 1.3.2"
- **State:** open; created 2025-05-18; 16 comments, 7 reactions
- **Versions:** Compose Compiler 1.3.2, Kotlin 1.8.0, AGP 8.1.1, React Native 0.73.x
- **Symptom:** `This version (1.3.2) of the Compose Compiler requires Kotlin version 1.7.20`
- **Root cause:** Confirmed by the official map (1.3.2 -> 1.7.20).
- **Workaround:** A user downgraded the Stripe package to 0.39.0.
- **Already solved?** **Yes.** Clear error, and Google says the Compose Compiler Gradle plugin removes the check for Kotlin 2.0+.
- **Evidence:** **Moderate.** Exact match to official docs; one main thread read.
- **Reproducible:** Yes. Old toolchain (Kotlin 1.8, AGP 8.1) + Android SDK.
- **Static detection:** Yes. `composeOptions.kotlinCompilerExtensionVersion` vs Kotlin version.
- **BridgeCheck value:** **Low.** Declining legacy problem.

### AND-06: Library compiled with a newer Kotlin than the project
- **Source:** https://github.com/invertase/react-native-google-mobile-ads/issues/863 (invertase/react-native-google-mobile-ads#863), "[🐛] Module was compiled with an incompatible version of Kotlin. The binary version of its metadata is 2.3.0, expected version is 2.1.0. [quick workaround: pin v16.3.4 exact]"
- **State:** closed (not_planned); created 2026-06-29, closed 2026-09-15; 10 comments, 7 reactions
- **Versions:** package 16.4.0, `play-services-ads` 25.4.0, Expo SDK 56, metadata 2.3.0 vs 2.1.0
- **Symptom:** `The binary version of its metadata is 2.3.0, expected version is 2.1.0`
- **Root cause:** Maintainer-supported: the upstream Google SDK, a non-breaking semver bump, brought in a Kotlin 2.3.0 requirement. Kotlin docs say forward compatibility is mostly, but not guaranteed, one language release ahead.
- **Workaround:** Pin exactly 16.3.4, or raise `kotlinVersion` to 2.3.0. The maintainer warned that this affects every other module.
- **Already solved?** Partly. The compiler names the JAR and versions, but often lists many files and not which *direct* dependency introduced them. `dependencyInsight` answers that if the user knows to run it.
- **Evidence:** **Strong.** Separate cases: GoogleCloudPlatform/recaptcha-enterprise-react-native#130 (18.9.x, 21 comments; a collaborator blamed Kotlin's compatibility model), google/dagger#4848, react-native-webview/react-native-webview#2578 (2022), fluttercommunity/plus_plugins#2942 (title only).
- **Reproducible:** Yes, and SDK-free. Kotlin 2.1 JVM project depending on a library built with Kotlin 2.3.
- **Static detection:** **Not from project files alone.** Needs the resolved graph plus each artifact's Kotlin metadata (Gradle cache JAR/AAR or `.module` files). A small curated list could catch known cases but would age quickly.
- **BridgeCheck value:** **Medium-high** if BridgeCheck may read the Gradle cache or parse a pasted build log and explain the options.

### AND-07: Build logic uses Gradle's embedded Kotlin, not the project's
- **Source:** https://github.com/google/dagger/issues/4848 (google/dagger#4848), "[2.57] Module was compiled with an incompatible version of Kotlin"
- **State:** closed (completed); created 2025-07-22, closed 2025-07-24; 11 comments, 10 reactions
- **Versions:** Hilt Gradle plugin 2.57, metadata 2.2.0 vs 2.0.0; commenters used Kotlin 2.2.0 with Gradle 8.14.1/8.14.3, AGP 8.11.x
- **Symptom:** `The binary version of its metadata is 2.2.0, expected version is 2.0.0`
- **Root cause:** A Dagger member suggested checking Kotlin in `buildSrc`/composite builds. Commenters traced it to `kotlin-dsl` using Gradle's embedded Kotlin. Consistent with the Gradle matrix (2.0.21 embedded from 8.12; 2.2.0 from 9.0.0).
- **Workaround:** Users reported Gradle 9.0.0-RC3, a newer `kotlin-dsl` version, or `kotlin("jvm")` instead of `kotlin-dsl`. A commenter said it was fixed at head.
- **Already solved?** **No clear tool found.** The message does not mention that build logic has its own Kotlin version, so users say "I have Kotlin 2.2.0 everywhere".
- **Evidence:** **Moderate-strong.** Several users in one thread plus the official matrix; one library.
- **Reproducible:** Yes, and SDK-free. Gradle 8.14.x, `buildSrc` with `kotlin-dsl`, Hilt plugin 2.57 as a dependency.
- **Static detection:** Partial. Wrapper version + `kotlin-dsl` in `buildSrc`/`build-logic` reveals the split; whether it *fails* depends on plugin metadata.
- **BridgeCheck value:** **High as an explanation**, info/warning severity. A version split on its own is normal and must not be reported as an error.

### AND-08: AGP 9 built-in Kotlin conflicts with `kotlin-android`
- **Source:** https://github.com/ionic-team/capacitor-filesystem/issues/79 (ionic-team/capacitor-filesystem#79), "AGP 9 build failure: "Cannot add extension with name 'kotlin'""
- **State:** closed (completed); created 2026-05-19, closed 2026-08-10; 4 comments, 2 reactions
- **Versions:** AGP 9.1.1, plugin 8.1.2, Capacitor 8.x, KGP 2.2.x
- **Symptom:** `Cannot add extension with name 'kotlin'`
- **Root cause:** Confirmed by the Android migration page, which lists this exact error.
- **Workaround:** Remove the plugin, or opt out with `android.builtInKotlin=false`. A contributor noted Capacitor 8 does not officially support AGP 9.
- **Already solved?** Partly. One of the two official error forms is self-explanatory; this one is not. Google and JetBrains publish AGP 9 upgrade skills, and there is the AGP Upgrade Assistant.
- **Evidence:** **Strong.** Official docs plus fluttercommunity/plus_plugins#3745, britannio/in_app_review#190 (38 reactions) and other migration requests. Silent variant: Kotlin/binary-compatibility-validator#312 (open, 22 reactions) reports `apiCheck` tasks simply never registered under AGP 9.
- **Reproducible:** Yes. AGP 9.x library module applying `org.jetbrains.kotlin.android`; Android SDK + JDK 17.
- **Static detection:** **Yes, good.** AGP >= 9 + `kotlin-android`/`kotlin-kapt`/`kotlinOptions {}`/KMP plugin with `com.android.library`, with `gradle.properties` checked for `android.builtInKotlin=false`. Third-party module files under `node_modules` can be scanned too.
- **BridgeCheck value:** **High.** Current, several related rules, and a whole-repo pre-upgrade report beats failing one module at a time.

### AND-09: Older KSP does not work with AGP 9 built-in Kotlin
- **Source:** https://github.com/google/ksp/issues/2729 (google/ksp#2729), "KSP uses kotlin.sourceSets DSL when using AGP Built-In Kotlin"
- **State:** closed (completed); created and closed 2025-12-12; 9 comments, 4 reactions
- **Versions:** AGP 9.0.0-beta05; fix tested by the reporter on `main`/2.3.4-SNAPSHOT
- **Symptom:** `Using kotlin.sourceSets DSL to add Kotlin sources is not allowed`
- **Root cause:** Stated by the error itself: KSP registered generated sources through a disallowed DSL.
- **Workaround:** `android.disallowKotlinSourceSets=false`, or a newer KSP.
- **Already solved?** Partly. The error suggests changing the DSL, which an app developer cannot do inside KSP; the real action is upgrading KSP.
- **Evidence:** **Moderate-strong.** google/ksp#2615 (19 reactions): a collaborator said KSP 2.3.1 is compatible with AGP 9.0; a user there asked how to find which KSP works with which AGP, with no answer in the comments read.
- **Reproducible:** Likely. AGP 9.0.x + KSP older than 2.3.4 + one processor; exact failing pairs need testing.
- **Static detection:** Yes (AGP + KSP versions). Caveat: AGP 9.0-9.5 silently raises KSP below 2.2.10-2.0.2, and AGP 9.6 drops that constraint.
- **BridgeCheck value:** **Medium-high.** No official KSP/AGP matrix was found.


## B. Android dependency and native build failures

### AND-10: Dependency requires a higher compileSdk than the project or AGP supports
- **Source:** https://github.com/Baseflow/flutter-permission-handler/issues/1556 (Baseflow/flutter-permission-handler#1556), "[Regression]: permission_handler_android 14.0.0 requires compileSdk 37, which no SDK platform or AGP release provides"
- **State:** open; created 2026-08-15; 3 comments, 35 reactions
- **Versions:** permission_handler_android 14.0.0, AGP 9.0.1, compileSdk 36
- **Symptom:** `:app is currently compiled against android-36`
- **Root cause:** AAR metadata `minCompileSdk` (mechanism documented by Android). The reporter adds that API 37 installs as `android-37.0` while AGP looks for `android-37`. **Caution:** the reporter's claim that *no* released AGP supports 37 conflicts with the current Android table, which lists AGP 9.1.1 as the minimum for 37.0.
- **Workaround:** Reporter: use `permission_handler: ^12.0.3`.
- **Already solved?** **Mostly.** `checkAarMetadata` names the dependency, required API and AGP's recommended maximum. The minor-API naming trap is not explained.
- **Evidence:** **Strong** for the class: juliansteenbakker/flutter_secure_storage#1224 (20 reactions), ABausG/home_widget#417 (19 reactions; dynamic `+` versions pulled an alpha needing API 37), proyecto26/react-native-inappbrowser#327 (2022).
- **Reproducible:** Yes. compileSdk 36 app + a dependency requiring 37; needs Android SDK.
- **Static detection:** Partial. compileSdk vs AGP: yes. compileSdk vs `minCompileSdk`: only from cached AARs. Dynamic versions (`1.+`): yes.
- **BridgeCheck value:** **Medium.** compileSdk/AGP/installed-platform check and a dynamic-version warning; do not re-implement `checkAarMetadata`.

### AND-11: Duplicate Kotlin stdlib classes
- **Source:** https://github.com/ionic-team/capacitor/issues/7866 (ionic-team/capacitor#7866), "[Bug]:  Duplicate class kotlin.collections.jdk8.CollectionsJDK8Kt found in modules kotlin-stdlib-1.8.22.jar -> kotlin-stdlib-1.8.22"
- **State:** closed (completed); created 2025-02-04, closed 2026-03-05 (a maintainer comment describes a backlog cleanup)
- **Counts:** 20 comments, 9 reactions
- **Versions:** Capacitor 7.0.1; kotlin-stdlib 1.8.22 vs kotlin-stdlib-jdk8 1.6.21
- **Symptom:** `Duplicate class kotlin.collections.jdk8.CollectionsJDK8Kt found in modules`
- **Root cause:** Confirmed by Kotlin docs: jdk7/jdk8 artifacts were merged into `kotlin-stdlib` in 1.8.0, so an older jdk8 artifact collides. KGP can align these versions, so modules without KGP may miss out (inference); a maintainer was unsure why the non-Kotlin module failed.
- **Workaround:** Maintainer: `androidxAppCompatVersion = '1.6.1'`. User: force matching stdlib versions with `resolutionStrategy`.
- **Already solved?** Partly. The error names both artifacts but not the merge.
- **Evidence:** **Strong.** Also fluttercommunity/plus_plugins#2018 (24 comments), react/react-native#35979, Shopify/flash-list#862 (last two by search listing only).
- **Reproducible:** Yes. Java-only Android app with stdlib 1.8.22 + stdlib-jdk8 1.6.21; Android SDK needed.
- **Static detection:** Partial. Direct declarations and lockfiles yes; the usual transitive case needs resolution.
- **BridgeCheck value:** **Medium-low.** Good log explanation; well documented and mostly 2023-2025.

### AND-12: Prebuilt native library not 16 KB aligned
- **Source:** https://github.com/wonday/react-native-pdf/issues/960 (wonday/react-native-pdf#960), "libpdfiumandroid.so not 16 KB aligned – Google Play 16 KB page-size requirement"
- **State:** open; created 2025-08-28; 30 comments, 51 reactions
- **Versions:** react-native-pdf 6.7.7 (patch in thread); `io.legere:pdfiumandroid`
- **Symptom:** `Align 0x1000 (4096)` instead of `Align 0x4000 (16384)`
- **Root cause:** Reporter's APK analysis: the bundled `.so` is 4 KB aligned. Consistent with Android docs (NDK r28+ aligns by default; prebuilts must be rebuilt).
- **Workaround:** User: `pdfiumandroid:1.0.32`. Owner: v7.0.0 released. Moving to 1.0.33 exposed AND-06 for some users.
- **Already solved?** **Detection: yes.** APK Analyzer, Android Studio lint, `zipalign -c -P 16`, `llvm-objdump` and Play Console. *Attribution* to a dependency is weaker.
- **Evidence:** **Strong.** Also super_native_extensions#548 (37 reactions) and rive-flutter#547 (27), both by search listing.
- **Reproducible:** Yes. Any AAR with a 4 KB-aligned arm64 `.so`; a tiny ELF fixture is enough for a parser.
- **Static detection:** Partial. Checked-in `.so`/AAR files and cached AARs can be parsed without a build; AGP < 8.5.1 and NDK < r28 are visible in build files.
- **BridgeCheck value:** **Medium.** A headless, CI-friendly `.so` -> Maven coordinate report. Overlap with Google tooling is real.

### AND-13: 16 KB failure blamed on the wrong dependency
- **Source:** https://github.com/googlesamples/mlkit/issues/975 (googlesamples/mlkit#975), "[Bug report] ML Kit Libraries for 16 KB Page Size Compatibility"
- **State:** closed (completed); created 2025-09-08, closed 2025-12-11; 54 comments, 19 reactions
- **Versions:** ML Kit vision-common 17.3.0, text-recognition 16.0.1
- **Symptom:** `Some libraries have LOAD segments not aligned at 16 KB boundaries`
- **Root cause:** Collaborator (2025-12-04): latest ML Kit libraries showed no issue; most reports traced to older **CameraX**, which ships `libimage_processing_util_jni.so`. Not everyone's case was shown to be CameraX.
- **Workaround:** Collaborator: CameraX 1.4.2 or higher.
- **Already solved?** **No, not the attribution.** The message names the `.so`, not the artifact that supplied it.
- **Evidence:** **Strong** that misattribution happens (54 comments, collaborator analysis). One thread, so not proof it is common elsewhere.
- **Reproducible:** Yes. App with a CameraX version below 1.4.2; Android SDK. Exact failing version to be confirmed.
- **Static detection:** From cached AARs, yes; from build files only for directly declared CameraX.
- **BridgeCheck value:** **Medium-high.** The best argument for the 16 KB check: say which coordinate owns the file.

### AND-14: Broken or partial NDK installation
- **Source:** https://github.com/software-mansion/react-native-reanimated/issues/4715 (software-mansion/react-native-reanimated#4715), "Can not build Android with react-native version 0.72.0"
- **State:** closed; created 2023-07-12, closed 2024-06-10; 34 comments, 8 reactions
- **Versions:** React Native 0.72.0, Reanimated 3.0.0/3.3.0, NDK 23.1.7779620
- **Symptom:** `[CXX1101] NDK at ... did not have a source.properties file`
- **Root cause:** **Unknown/mixed.** The message implies an incomplete NDK directory. Thread comments cover several different failures.
- **Workaround:** Users tried cleaning and other NDK versions; no confirmed single fix.
- **Already solved?** Partly. The error gives the path but not "delete and reinstall".
- **Evidence:** **Moderate.** Same code in flutter/flutter#149798, #139925 (`ndk-bundle` path) and margelo/react-native-mmkv#497, usually beside other errors.
- **Reproducible:** Very easily. Create an empty `ndk/<version>` directory.
- **Static detection:** Yes. `ndkVersion`, `local.properties`/`ANDROID_HOME`, and presence of `source.properties`.
- **BridgeCheck value:** **Medium.** Cheap, near-zero false positives, but modest demand evidence.

## C. iOS Xcode, Swift, framework, Swift Package and linker failures

### IOS-01: Vendor binary has no arm64 simulator slice (Google Maps)
- **URL / ID:** https://github.com/googlemaps/google-maps-ios-utils/issues/355
- **Title:** GoogleMaps don't compile at Macbook with M1 chip
- **State / date:** closed (completed); opened 2021-01-11, closed 2021-12-01; 143 comments; label priority p1
- **Affected versions:** Apple silicon Macs. A contributor said (2022-03-07) that as of Maps SDK 6.0.1 only the XCFramework variant `6.0.1-beta` worked on the simulator without Rosetta.
- **Symptom:** `building for iOS Simulator, but linking in object file built for iOS` (GooglePlaces.framework, arm64)
- **Root cause:** Supported. Contributor: the SDK "does not yet contain the architecture necessary". Apple TN3117 documents the same error class.
- **Workaround:** Physical device; the XCFramework build; temporary `EXCLUDED_ARCHS` for the simulator SDK (TN3117).
- **Already solved?** Partly. The linker names the file, and TN3117 explains the fix: https://developer.apple.com/documentation/technotes/tn3117-resolving-build-errors-for-apple-silicon (revised 2026-03-11).
- **Evidence:** Strong (contributor plus Apple docs).
- **Reproducibility:** High. Reproduced locally with a two-file C fixture (EXP-1). Needs Xcode's iOS SDKs to generate; a prebuilt fixture could be checked in.
- **Static detection:** Yes: XCFramework `Info.plist`; Mach-O platform for bare `.framework`/`.a`.
- **BridgeCheck value:** Medium-High. Finds every offending dependency before a build.

### IOS-02: Same gap, still open (ML Kit)
- **URL / ID:** https://github.com/googlesamples/mlkit/issues/810
- **Title:** [Feature Request] Support for Simulators on M1 Apple Silicon / arm64 architecture
- **State / date:** open; 2024-04-19; 54 comments, still active in mid-2026
- **Affected versions:** None stated in the issue body. A 2026-05-25 comment uses "iOS 26.5" as an example runtime.
- **Symptom:** No arm64 simulator support (feature request; no error excerpt taken)
- **Root cause:** Missing vendor slice, per reporters. No vendor explanation seen in the comments read.
- **Workaround:** Users suggest the "universal" simulator runtime under Rosetta (`xcodebuild -downloadPlatform iOS -architectureVariant universal`), or an unofficial third-party patch. Neither was tested.
- **Already solved?** No, only the vendor can fix it.
- **Evidence:** Moderate. Long-lived and active, but framed as a feature request.
- **Reproducibility:** High with the IOS-01 fixture; needs the ML Kit pods for the real case.
- **Static detection:** Yes, as IOS-01. Also flag `EXCLUDED_ARCHS[sdk=iphonesimulator*] = arm64` in `project.pbxproj`, `.xcconfig` and `Podfile`.
- **BridgeCheck value:** Medium-High. Shows that IOS-01 is not merely historical.

### IOS-03: Binary target pulled into a platform it has no slice for
- **URL / ID:** https://github.com/swiftlang/swift-package-manager/issues/4388 (SR-15196; duplicate SR-15836 / #4351)
- **Title:** [SR-15196] Binary target required for compilation despite being a conditional dependency
- **State / date:** open; 2021-09-14; 33 comments
- **Affected versions:** Xcode 12.5.1 and 13.0 beta 5 (report); confirmed by users up to 14.1 RC2
- **Symptom:** `While building for tvOS Simulator, no library for this platform was found in '…GoogleMobileAds.xcframework'`
- **Root cause:** Supported. SwiftPM did not apply platform conditions to binary targets; a SwiftPM contributor called it "a significant issue".
- **Workaround:** Split products per platform; put `condition: .when(platforms:)` in the package that owns the binary target.
- **Already solved?** Largely. A commenter quotes the Xcode 14.3 notes as fixing it (85762201). One user says it is gone in 14.3; another found a layout that still failed in the 14.3 beta. The issue remains open.
- **Evidence:** Strong for Xcode <= 14.2; Weak for current Xcode.
- **Reproducibility:** The missing-slice half is easy; the SwiftPM bug needs an old Xcode.
- **Static detection:** Yes: compare declared platforms/conditions (`swift package dump-package`) with XCFramework `Info.plist`.
- **BridgeCheck value:** Medium for slice-vs-platform comparison; Low for the old bug.

### IOS-04: Misleading "SDK is not supported by the compiler" (Lottie)
- **URL / ID:** https://github.com/airbnb/lottie-ios/issues/1963
- **Title:** lottie-spm compilation fails with Xcode 14.3 beta
- **State / date:** closed (completed); 2023-02-17 to 2023-03-27; 29 comments
- **Affected versions:** Lottie 4.1.3; XCFramework built with Swift 5.5.2; Xcode 14.3 betas / Swift 5.8
- **Symptom:** `Failed to build module 'Lottie'; this SDK is not supported by the compiler`
- **Root cause:** Supported. The commenter who wrote the compiler fix (tshortli) explained that the message means the textual interface failed to type-check. The real error, earlier in the log, was an availability error, `'MainActor' is only available in macOS 10.15 or…` (excerpt truncated). Fixed by apple/swift PR 64412; a maintainer confirmed it in Xcode 14.3 RC 2.
- **Workaround:** Use the source package (`lottie-ios`) instead of the binary one.
- **Already solved?** This instance, yes. The misleading message is still there in Swift 6.2.1 (EXP-2).
- **Evidence:** Strong.
- **Reproducibility:** High, using only `swiftc` and a hand-edited `.swiftinterface` (EXP-2).
- **Static detection:** Weak before a build: a header version gap is normal and **not** an error. Reliable from a build log: find the first error located in a `.swiftinterface`.
- **BridgeCheck value:** High for log explanation; Low (and false-positive prone) as a static version check.

### IOS-05: Same message, Firebase zip XCFrameworks
- **URL / ID:** https://github.com/firebase/firebase-ios-sdk/issues/11947
- **Title:** Swift 5.9 Support
- **State / date:** closed (completed); 2023-10-16 to 2023-12-28; 28 comments
- **Affected versions:** Firebase 10.16.0 (others report 10.18.0); built with Swift 5.7.1; Xcode 15.0 / Swift 5.9
- **Symptom:** `Failed to build module 'FirebaseCoreInternal'; this SDK is not supported by the compiler`
- **Root cause:** **Unknown.** A maintainer said XCFrameworks should be forward compatible and that their Xcode 14.1-built ones worked in 15.0.1. The reporter used Bazel and never fixed the zip route.
- **Workaround:** The reporter switched to SwiftPM.
- **Already solved?** No. The thread shows users wrongly concluding that they need a rebuild with the matching compiler.
- **Evidence:** Strong for the symptom and confusion; Weak for the cause.
- **Reproducibility:** This case, no. The message class, yes (EXP-2).
- **Static detection:** No reliable method.
- **BridgeCheck value:** High for log explanation.
- **Supporting source:** https://forums.swift.org/t/80485 (2025-06-16), where a respondent also calls the message a misleading "catch-all".

### IOS-06: Dynamic XCFramework from a binary-only package is not embedded
- **URL / ID:** https://github.com/swiftlang/swift-package-manager/issues/6069
- **Title:** Package containing single binary target can't be embedded into an app via Xcode, causes app to crash
- **State / date:** open; 2023-01-20; 9 comments
- **Affected versions:** lottie-spm 4.0.1; users report the same with 4.2.0 (2023)
- **Symptom:** App crashes on a physical device; simulator and tests work. A commenter reports a dyld file-not-found error.
- **Root cause:** Reporter (a Lottie maintainer): without a regular target the package does not appear under "Frameworks, Libraries, and Embedded Content". Whether SwiftPM or Xcode is at fault was not settled.
- **Workaround:** Add a stub source target; add the package directly to the app project; copy the framework in a script phase.
- **Already solved?** Not confirmed. No fix seen, and not tested on Xcode 26.
- **Related, same symptom family:** SPM #4514 (SR-13345, open, 2020-08-04, Xcode 12 beta 3) and #4511 (SR-13366, open, 2020-08-07, Xcode 12 betas, later reported on 13.1): https://github.com/swiftlang/swift-package-manager/issues/4514 , https://github.com/swiftlang/swift-package-manager/issues/4511
- **Evidence:** Strong for recurrence (three independent reports); Moderate for the mechanism.
- **Reproducibility:** Medium. Needs Xcode and probably a signed device build. A synthetic `.app` with a missing framework is easy.
- **Static detection:** Package shape: partly. Built `.app`: yes, `otool -L` / `otool -l` against `Frameworks/`.
- **BridgeCheck value:** High. The failure is at runtime and device-only, so the build gives no warning.

### IOS-07: Tuist links but does not embed a dynamic XCFramework
- **URL / ID:** https://github.com/tuist/tuist/issues/10296
- **Title:** XcodeProj integration: dynamic xcframework inside SPM package not embedded in app bundle
- **State / date:** open; 2026-04-16; 2 comments
- **Affected versions:** dotlottie-ios 0.15.2, Tuist 4.180.0, Xcode 26.4
- **Symptom:** `Library not loaded: @rpath/DotLottiePlayer.framework/DotLottiePlayer`
- **Root cause:** Reporter: Tuist treats the dynamic XCFramework as static. An automated bot comment points to a "static-first rule" in `PackageInfoMapper.swift`; **no human maintainer confirmed it** in the comments read.
- **Workaround:** None: the four configuration changes and the clean reinstall the reporter tried did not embed it. Products wrapping only a binary target do embed.
- **Already solved?** No. Tuist's own warning calls the binary static.
- **Evidence:** Moderate. Detailed and recent, but a single reporter.
- **Reproducibility:** Medium; needs Tuist and Xcode.
- **Static detection:** Yes: Mach-O filetype gives static vs dynamic, then check embedding in the project or built app.
- **BridgeCheck value:** High. Recent evidence for the IOS-06 check.

### IOS-08: Library not loaded after a CocoaPods SDK upgrade (Facebook)
- **URL / ID:** https://github.com/meta/facebook-ios-sdk/issues/2121
- **Title:** dyld[38703]: Library not loaded: @rpath/FBSDKCoreKit.framework/FBSDKCoreKit
- **State / date:** closed (not planned); 2022-10-01 to 2026-03-11; 92 comments
- **Affected versions:** SDK 15.0.0, Xcode 13.1, CocoaPods
- **Symptom:** as in the title; crash at launch
- **Root cause:** Unknown. Closed as tied to an older SDK/toolchain, without a diagnosis.
- **Workaround:** Users: embed the framework manually, or downgrade to 14.1.0. Manual embedding gave another user a "Multiple commands produce" error.
- **Already solved?** Not explained; dyld names the library but not why it is missing.
- **Evidence:** Strong for the symptom; Weak for the cause.
- **Reproducibility:** Low for this case; High for the class with a synthetic `.app`.
- **Static detection:** Yes on a built `.app` (as IOS-06).
- **BridgeCheck value:** High for the shared check.

### IOS-09: Static frameworks wrongly embedded in the app
- **URL / ID:** https://github.com/firebase/firebase-ios-sdk/issues/6472
- **Title:** Xcode 12 GM Archive Error SPM - unexpected Mach-O header code: 0x72613c21
- **State / date:** closed (completed); 2020-09-16 to 2021-04-27; 160 comments
- **Affected versions:** Xcode 12 GM (12A7208), Firebase 6.32-spm-beta; maintainer still saw it in 12.3 beta 1
- **Symptom:** `Found an unexpected Mach-O header code: 0x72613c21` on App Store upload
- **Root cause:** Supported. Maintainers: static frameworks were copied into `Frameworks/`; they described it as an Xcode bug. (0x72613c21 is the ASCII `!<ar` archive magic, byte-swapped: catalog author's reading.)
- **Workaround:** Delete only the *static* frameworks from the bundle; the maintainer suggested `file` to tell them apart.
- **Already solved?** The Xcode bug appears historical (fixing version not captured). Manual "Embed & Sign" of a static framework is still conceivable; not tested.
- **Evidence:** Strong.
- **Reproducibility:** High synthetically: put an `ar` archive in `X.app/Frameworks/Foo.framework/Foo`.
- **Static detection:** Yes on a built `.app`/`.xcarchive`: first bytes `!<arch>`. `Info.plist` does **not** reveal linkage (EXP-4).
- **BridgeCheck value:** Medium. Cheap by-product of the IOS-06 check.

### IOS-10: Dependency duplicated inside a binary framework and the app
- **URL / ID:** https://github.com/swiftlang/swift-package-manager/issues/4414 (SR-14752)
- **Title:** [SR-14752] Receiving runtime warnings about duplicated dependencies while trying to integrate framework with @_implementationOnly imports
- **State / date:** open; 2021-06-09; 1 comment
- **Affected versions:** Not stated
- **Symptom:** `Class XXX is implemented in both X and Y. One of the two will be used.`
- **Root cause:** Reporter's setup: the XCFramework and the app both include dependency A. No maintainer analysis.
- **Workaround:** None in the issue.
- **Second source:** https://forums.swift.org/t/59220 (2022-07-26): FooSDK.xcframework plus Apollo 0.49.1. The author reported in 2023 finding no fix.
- **Already solved?** Only by a runtime console message.
- **Evidence:** Moderate: two independent reports, little authoritative analysis.
- **Reproducibility:** High; reproduced locally with two dylibs (EXP-3).
- **Static detection:** Yes: intersect `nm -gU` `_OBJC_CLASS_$_*` symbols across binaries in the app. Pure-Swift classes need different symbols (EXP-3).
- **BridgeCheck value:** Medium-High. Relevant to KMP frameworks that bundle dependencies; that link is an inference.

### IOS-11: Xcode 26 explicit modules expose private-module problems
- **URL / ID:** https://github.com/Tencent/wcdb/issues/1467
- **Title:** xcode26 extension中使用会报错Unable to find module dependency: 'WCDB_Private'… (truncated)
- **State / date:** closed (completed); 2025-09-12 to 2025-11-11; 30 comments
- **Affected versions:** Xcode 26; WCDB version given only as "latest"
- **Symptom:** `Unable to find module dependency: 'WCDB_Private'`
- **Root cause:** Partly supported. A repo contributor says the prebuilt framework was built with `SWIFT_ENABLE_EXPLICIT_MODULES=NO`, that Xcode 26 enables it by default, and that the module map had to change. The maintainer only said "Fixed in the latest version".
- **Workaround:** Restructure the module map; upgrade.
- **Related:** https://github.com/instacart/TrueTime.swift/issues/119 (open, 2025-06-13, `'CTrueTime'`). Disabling Explicitly Built Modules worked for several users but not all; one needed a Podfile hook. Also https://forums.swift.org/t/80516 (2025-06-17), where causes and fixes vary (including importing `Testing` in a main target).
- **Already solved?** Partly. Xcode names the module but not the reason.
- **Evidence:** Strong that it recurs; Moderate on cause. "Unable to find module dependency" has **several** causes.
- **Reproducibility:** Medium; needs Xcode 26. Not attempted.
- **Static detection:** Partial: private/undeclared modules imported by a `.swiftinterface` but absent from any `module.modulemap`. Unproven.
- **BridgeCheck value:** Medium. Current, but a precise rule needs a prototype.

### IOS-12: Prebuilt React Native core vs RNFirebase pods
- **URL / ID:** https://github.com/invertase/react-native-firebase/issues/8883
- **Title:** [🐛] compile errors with react-native CLI + pre-compiled iOS distribution default on RN 0.84 - … (truncated)
- **State / date:** closed (completed); 2026-02-12 to 2026-09-03; 56 comments
- **Affected versions:** React Native 0.84 (upgrade from 0.83)
- **Symptom:** `include of non-modular header inside framework module`
- **Root cause:** Supported by the maintainer's workaround: RN 0.84 uses precompiled iOS binaries by default, which conflicts with how the RNFB pods are built.
- **Workaround:** `RCT_USE_PREBUILT_RNCORE=0`, or a Podfile `pre_install` hook forcing static linking.
- **Already solved?** Closed as completed; PR #9200 ("allow non-modular React includes in RNFB podspecs") closed 2026-08-19. The fixed version was not checked.
- **Evidence:** Strong.
- **Reproducibility:** Low as a small fixture (full RN app and CocoaPods).
- **Static detection:** Possible from `package.json` and `Podfile`, but framework-specific.
- **BridgeCheck value:** Low. React Native is outside the target audience; useful only as evidence of prebuilt/source mixing.

### IOS-13: binaryTarget URL/checksum drifts from the release
- **URL / ID:** https://github.com/holzschu/ios_system/issues/173
- **Title:** ios_system 3.0.6 downloads artifact bundles from 3.0.4
- **State / date:** open; 2026-10-02; 10 comments
- **Affected versions:** ios_system 3.0.6 / 3.0.7
- **Symptom:** Tag 3.0.6 fetches v3.0.4 artifacts; re-tagging then changed the checksums
- **Root cause:** Supported. The tag predates the `Package.swift` update; the owner confirmed that a new tag produced different checksums.
- **Workaround:** A commenter proposed automating build, checksum, manifest, tag and release in that order.
- **Already solved?** Mismatches: yes. Apple docs say Xcode shows an error when the checksum differs. A stale but *matching* URL passes silently.
- **Evidence:** Strong for this package; one report, so not evidence of prevalence.
- **Reproducibility:** High and cheap; no Xcode needed for the manifest check.
- **Static detection:** Yes: compare the tag/version with version strings in `binaryTarget` URLs. Heuristic, because pinning an older artifact can be deliberate.
- **BridgeCheck value:** Low-Medium. Mostly helps package publishers.

## D. Kotlin Multiplatform framework generation and integration

### KMP-01 User script sandboxing breaks embedAndSign
- **Source:** KT-62745, https://youtrack.jetbrains.com/issue/KT-62745, "iOS application build is failing if script sandboxing option is enabled in Xcode"
- **State:** Fixed. Created 2023-10-19, resolved 2023-12-18, 1 vote.
- **Corroboration:** KT-60643 (https://youtrack.jetbrains.com/issue/KT-60643, created 2023-07-24, Third Party Problem). Its reporter later traced the failure to this setting.
- **Affected:** 1.9.20-RC. KT-60643 states none.
- **Symptom:** "iosApp.app/Frameworks: Operation not permitted"
- **Root cause:** Supported by a JetBrains commenter and docs: `ENABLE_USER_SCRIPT_SANDBOXING` blocks the write. A Gradle daemon started inside the sandbox can stay broken.
- **Workaround:** Set it to NO, then run `./gradlew --stop`.
- **Already solved?** Largely. KGP 2.5.0 has FATAL `XcodeUserScriptSandboxingDiagnostic`, which names the setting, the fix and the daemon stop. That object is present in the v2.1.0 source and absent by that name in v2.0.0 (an earlier plain message may exist; not checked).
- **Evidence:** Strong (two independent reports, docs, KGP check).
- **Reproducibility:** High. Wizard project with one build setting flipped; needs macOS and Xcode.
- **Static:** Yes, `project.pbxproj` plus `.xcconfig`. An absent key needs care: the default depends on the project template and Xcode.
- **BridgeCheck value:** Low to medium. Only adds a check before the build, and CI/repo linting.

### KMP-02 Xcode asks for an architecture with no Kotlin target
- **Source:** KT-50616, https://youtrack.jetbrains.com/issue/KT-50616, "Sample App Doesn't run on Apple Silicon: Task 'embedAndSignAppleFrameworkForXcode' not found..."
- **State:** Answered. Created 2021-12-31, resolved 2022-01-11, 1 vote.
- **Corroboration:** KT-66054 (https://youtrack.jetbrains.com/issue/KT-66054, Open, created 2024-02-23, 5 votes) asks for a better message when the task is silently SKIPPED. KT-91754 (https://youtrack.jetbrains.com/issue/KT-91754, Answered, 2026-11-17, Kotlin 2.5.0-Beta2) is the macOS variant and shows the new diagnostic firing.
- **Affected:** 1.6.10; none stated on KT-66054.
- **Symptom:** "Task 'embedAndSignAppleFrameworkForXcode' not found in project ':shared'"
- **Root cause:** Supported. Community commenter Rick Clephas explained the missing `iosSimulatorArm64`; the reporter confirmed the fix. JetBrains confirmed the project-side cause on KT-91754.
- **Workaround:** Declare the target, or set `EXCLUDED_ARCHS`.
- **Already solved?** Yes on current Kotlin: FATAL `XcodeArchitectureNotConfiguredInGradle`, present in v2.4.0 and absent in v2.3.0 source. Projects on 2.3.0 and older do not get it.
- **Evidence:** Strong.
- **Reproducibility:** High. Omit one target.
- **Static:** Mostly. Targets in `build.gradle.kts` against `ARCHS`, `EXCLUDED_ARCHS`, `SUPPORTED_PLATFORMS` in pbxproj. Convention plugins and loops defeat naive parsing.
- **BridgeCheck value:** Medium for Kotlin 2.3.x and older, low for 2.4+.

### KMP-03 x86_64 Apple targets and Intel hosts dropped
- **Source:** KT-84955, https://youtrack.jetbrains.com/issue/KT-84955, "Deprecate apple x86_64 targets as Error"
- **State:** Fixed. Created 2026-03-13, resolved 2026-08-31. JetBrains bot comment: shipped in 2.5.0. Scope: `macosX64`, `watchosX64`, `tvosX64`.
- **Related:** KT-92588 (https://youtrack.jetbrains.com/issue/KT-92588, As Designed, created and closed 2026-12-10): 2.5.0 refuses Intel Mac hosts.
- **Affected:** 2.5.0.
- **Symptom (KT-92588):** "does not support your current host platform: macos-x86_64"
- **Root cause:** Confirmed intentional by JetBrains.
- **Important nuance:** `iosX64` is NOT in the deprecated table. The targets page still lists it as Tier 3. Do not flag it as removed.
- **Workaround:** Apple silicon host, or stay on an earlier Kotlin.
- **Already solved?** Mostly: `NativeHostNotSupportedError` and `DeprecatedKotlinNativeTargetsDiagnostic`. The host message is only a WARNING and tasks are SKIPPED, so a later failure may look unrelated **[inference]**.
- **Evidence:** Strong for the change, weak for how many people it hurts (one report found).
- **Reproducibility:** Target part high; host part needs an Intel Mac.
- **Static:** Yes. Kotlin version in `libs.versions.toml`, targets in `build.gradle.kts`, host arch, CI runner labels.
- **BridgeCheck value:** Medium as an upgrade pre-check.

### KMP-04 Xcode newer than Kotlin supports
- **Source:** KT-76460, https://youtrack.jetbrains.com/issue/KT-76460, "Kotlin/Native iOS build error with Xcode 16.3 / iPhoneOS18.4.sdk due to 'incorrectly set up search paths'"
- **State:** Duplicate. Created 2025-04-01, resolved 2025-04-05, 18 votes (highest of the integration failures reviewed).
- **Affected:** Xcode 16.3. No Kotlin version field set.
- **Symptom:** cinterop fails on SDK module `_stddef`, requiring "found_incompatible_headers__check_search_paths"
- **Root cause:** Reporter analysis of an SDK modulemap change. A JetBrains commenter says the similar Xcode 26 error is a different problem, fixed in Kotlin 2.2.20 (KT-79571, only title and resolved state checked).
- **Workaround:** Use a Kotlin version that supports the Xcode in use.
- **Already solved?** Partly. `XcodeVersionTooHighWarning` says untested, but does not name the Kotlin version to move to or explain the later error.
- **Evidence:** Strong (votes, plus official table).
- **Reproducibility:** Medium. Needs an old Kotlin with a specific Xcode. The version check itself is testable with text fixtures.
- **Static:** Yes. Kotlin version, Gradle wrapper, AGP version, `xcodebuild -version`.
- **BridgeCheck value:** High. Joins four versions against the official table.

### KMP-05 "No such module" in the editor although the build succeeds
- **Source:** KT-73631, https://youtrack.jetbrains.com/issue/KT-73631, "Xcode displays 'No such module Shared' after modifying shared framework..."
- **State:** Submitted (open). Created 2024-12-03, 10 votes.
- **Related:** KT-76278 (https://youtrack.jetbrains.com/issue/KT-76278, Fixed 2026-11-10, 6 votes); KT-49591 (open, 10 votes, title only read).
- **Affected:** 2.0.0, 2.1.20.
- **Symptom:** "No such module Shared"
- **Root cause:** Supported by KT-76278's description: Xcode indexes search paths using the `Debug` configuration whatever the scheme selects. That it explains KT-73631 is likely, not confirmed there.
- **Workaround:** Reporter-specific build-phase copy. Docs say set `KOTLIN_FRAMEWORK_BUILD_TYPE` for custom configurations.
- **Already solved?** Fix is in 2.5.20-Beta1, not in stable 2.5.0. `UnknownAppleFrameworkBuildType` covers only the missing build type.
- **Evidence:** Strong (several reporters, JetBrains explanation).
- **Reproducibility:** Medium. The editor index state is hard to assert automatically; the configuration is not.
- **Static:** Yes. Custom configuration names in pbxproj, missing `KOTLIN_FRAMEWORK_BUILD_TYPE`, `FRAMEWORK_SEARCH_PATHS`.
- **BridgeCheck value:** Medium to high up to 2.5.0, then falling once 2.5.20 is stable.

### KMP-06 Several Kotlin frameworks in one app
- **Source:** KT-42254, https://youtrack.jetbrains.com/issue/KT-42254, "Multiple debug static frameworks (cocoapods) with compiler caches aren't properly isolated"
- **State:** Submitted (open). Created 2020-09-28, 14 votes.
- **Corroboration:** InsertKoinIO/koin#1933 (https://github.com/InsertKoinIO/koin/issues/1933, closed, 2024-08-03) and mirzemehdi/KMPNotifier#135 (https://github.com/mirzemehdi/KMPNotifier/issues/135, closed, 2025-04-05) show the runtime message. In Koin, one commenter traced their own case to two frameworks, `shared` and `shared-ui`.
- **Affected:** None stated; Koin report used koin 3.5.6.
- **Symptom:** "duplicate symbol '_ktypew:kotlin.Any'" or "runtime assert: runtime injected twice"
- **Root cause:** Issue description: static debug frameworks with compiler caches are not isolated.
- **Workaround:** One umbrella framework, or `kotlin.native.cacheKind=none` (slower builds). The property was removed in Kotlin 2.3.20 in favour of a DSL (KGP v2.5.0 source), which worked on 2.4.21 ([reproduction](reproductions/kmp-06-07/README.md)).
- **Deeper limitation:** Each framework carries its own copy of its dependencies, so shared types differ. KT-42250 (https://youtrack.jetbrains.com/issue/KT-42250, Open, 107 votes); KT-85401 is a 2026 duplicate.
- **Already solved?** No KGP diagnostic found by name in v2.5.0. The runtime message links to the issue but does not say which frameworks. The Swift export docs also warn against linking both export styles to one Xcode target.
- **Evidence:** Strong (open issue plus independent downstream reports).
- **Reproducibility:** Reproduced at launch on 2026-12-24 ([details](reproductions/kmp-06-07/README.md)); the link was only a warning.
- **Static:** Yes. Count modules declaring `binaries.framework` or `cocoapods`, then check which are referenced by pbxproj, Podfile or run scripts.
- **BridgeCheck value:** High.

### KMP-07 Missing `-lsqlite3` with a static framework
- **Source:** sqldelight/sqldelight#5368, https://github.com/sqldelight/sqldelight/issues/5368, "linkDebugFrameworkIosArm64 fails with 'Undefined symbols for architecture arm64'"
- **State:** Closed. Created and closed 2024-07-22, 14 comments.
- **Corroboration:** #4904 (2023-12-11), #3846 (2023-01-23), #1442 (2019-08-21, 37 comments; title only read), all at https://github.com/sqldelight/sqldelight/issues/N.
- **Affected:** SQLDelight 2.0.2 with Kotlin 2.0.20-Beta2; 2.0.1 with 1.9.21; 1.5.5 / 2.0.0-alpha05 with 1.8.0.
- **Symptom:** "_sqlite3_bind_blob", referenced from: ...
- **Which case:** the issue as opened failed in a Gradle link and is probably a dynamic framework. The static case is in its comments of 2024-09-02 (SQLDelight 2.0.2, Kotlin 2.0.20).
- **Root cause:** Supported by a SQLDelight collaborator: the flag is not reaching the linker for the module that links. SQLDelight docs state that for a static framework `linkSqlite` has no effect and Xcode must add `-lsqlite3`.
- **Workaround:** `-lsqlite3` in Xcode Other Linker Flags, or in the linking module.
- **Already solved?** Documented, but no tool found that checks it.
- **Evidence:** Strong (recurring 2019 to 2024, collaborator, docs). The collaborator repeated the static requirement on 2025-08-20 (https://github.com/sqldelight/sqldelight/pull/5828).
- **Reproducibility:** Reproduced on 2026-12-24 with Kotlin 2.4.21 ([details](reproductions/kmp-06-07/README.md)).
- **Static:** Yes. SQLDelight native driver dependency, `isStatic = true`, `OTHER_LDFLAGS` without sqlite3, no sqlite3 pod.
- **BridgeCheck value:** High. Needs several files read together, which no single tool does.
- **Do not conflate:** missing `_sqlite3_load_extension` on macOS is another problem (#5305, open, 2024-06-15; #5965). `-lsqlite3` does not fix it.

### KMP-08 Static output drops linker options from `.def` files
- **Source:** KT-85865, https://youtrack.jetbrains.com/issue/KT-85865, "Native: when embedding linker options from .def files to the static output, the compiler ignores all flags after the first one that is not -l or -framework"
- **State:** Open. Created 2026-04-20, 1 vote. KT-91084 (https://youtrack.jetbrains.com/issue/KT-91084) is a duplicate, 2026-10-31.
- **Affected:** 2.4.21.
- **Symptom:** App link fails with undefined symbols from frameworks that are listed in `linkerOpts`.
- **Root cause:** Confirmed; the issue cites the exact compiler source lines.
- **Workaround:** None stated. Putting `-l` and `-framework` first follows from the cause **[inference]**.
- **Already solved?** No; no matching diagnostic found.
- **Evidence:** Moderate (precise cause, two reports, low votes).
- **Reproducibility:** High. `.def` with `linkerOpts = -L/foo -lbar`, static framework.
- **Static:** Yes, unusually cleanly: read the `.def` files and `isStatic`.
- **BridgeCheck value:** Medium. Cheap and low in false positives, but niche.

### KMP-09 embedAndSign used with CocoaPods dependencies
- **Source:** KT-64096, https://youtrack.jetbrains.com/issue/KT-64096, "Diagnostic when embedAndSign used for framework with cocoapods-dependencies"
- **State:** Fixed. Created 2023-12-05, resolved 2024-02-21.
- **Affected:** None stated. Opt-out property exists since 2.0.10.
- **Symptom (user comment):** "'embedAndSign' task can't be used in a project with dependencies to pods."
- **Root cause:** Stated in the issue: pods are not copied into the bundle, or symbols duplicate.
- **Workaround:** Integrate through CocoaPods, migrate to SwiftPM import, or opt out with `kotlin.apple.deprecated.allowUsingEmbedAndSignWithCocoaPodsDependencies=true`.
- **Already solved?** Yes, by KGP.
- **Evidence:** Strong.
- **Reproducibility:** High.
- **Static:** Yes.
- **BridgeCheck value:** Low. Do not duplicate. Reporting the opt-out property as a risk is the only addition.

### KMP-10 Transitive modules missing from the Swift API
- **Source:** KT-69391, https://youtrack.jetbrains.com/issue/KT-69391, "KMP - transitive gradle module API dependencies are not exported to Swift"
- **State:** Answered (by design). Created 2024-06-25, resolved 2024-07-03, 0 votes.
- **Related:** KT-59788 (https://youtrack.jetbrains.com/issue/KT-59788, Answered, 2023-06-30): long module prefixes on class names.
- **Affected:** 2.0.0.
- **Symptom:** Only module `C`'s classes appear by default in Swift.
- **Root cause:** Confirmed by JetBrains: dependencies need explicit `export()`. `transitiveExport` is not recommended.
- **Workaround:** `export(project(":moduleA"))` with an `api` dependency.
- **Already solved?** Documented. Swift export makes each Gradle project its own Swift module.
- **Evidence:** Moderate.
- **Reproducibility:** High.
- **Static:** Partly. `transitiveExport = true` is easy to spot; intent to export is not knowable.
- **BridgeCheck value:** Low to medium. Informational only.

## E. Kotlin-to-Swift API interoperability

### INT-01 Missing `@Throws` terminates the app
- **Source:** KT-75100, https://youtrack.jetbrains.com/issue/KT-75100, "`suspend fun` without `@Throws` crashes although it already requires `try` in Swift"
- **State:** As Designed. Created 2025-02-11, resolved 2025-03-11, 0 votes.
- **Corroboration:** KT-62505 (https://youtrack.jetbrains.com/issue/KT-62505, Open, 2023-10-11, 1 vote) and KT-41879 (https://youtrack.jetbrains.com/issue/KT-41879, As Designed, 2020-09-14, reproduced by JetBrains).
- **Affected:** 2.1.0; the behaviour is still documented.
- **Symptom:** "if you forget the annotation the app will actually crash"
- **Root cause:** Confirmed by JetBrains and docs: suspend functions without `@Throws` propagate only `CancellationException`; other exceptions terminate the program.
- **Workaround:** Annotate, or return a result type.
- **Already solved?** Not for ObjC export; no such KGP diagnostic found. Swift export error behaviour was not verified.
- **Evidence:** Strong on behaviour, moderate on frequency (three reports, few votes).
- **Reproducibility:** High. One function and a Swift caller.
- **Static:** Candidates only. Public suspend functions without `@Throws` in Kotlin source. Whether one really throws is not decidable, and the generated header still shows an error parameter.
- **BridgeCheck value:** Medium, as an opt-in audit. High false-positive risk; never an error.

### INT-02 Trailing underscores from name collisions
- **Source:** KT-48072, https://youtrack.jetbrains.com/issue/KT-48072, "Native: unexpected Obj-C _ suffixing for interfaces with properties of the same name but different types"
- **State:** Backlog (open). Created 2021-08-04, 10 votes. Example uses Kotlin 1.3.1.
- **Symptom:** `swift_name("height_")` in the header. A later commenter: "It took way too long to debug".
- **Root cause:** ObjC export renames colliding members. Docs say the class-renaming algorithm is not stable and can change between Kotlin releases.
- **Workaround:** `@ObjCName`, or `-Xbinary=objcExportIgnoreInterfaceMethodCollisions=true` (a commenter warns it removes a safety net).
- **Already solved?** Partly. SKIE restores overloaded function names; whether it covers this property case was not verified. Swift export docs say it removes underscores.
- **Evidence:** Strong.
- **Reproducibility:** High; the issue contains the full fixture.
- **Static:** From an already generated `.h`: `swift_name("...")` with a trailing `_`. Names that legitimately end in `_` are false positives.
- **BridgeCheck value:** Medium to high. Comparing headers between two Kotlin versions would catch silent Swift API renames.

### INT-03 Coroutine-interop plugin does not support the Kotlin version
- **Source:** touchlab/SKIE#142, https://github.com/touchlab/SKIE/issues/142, "Support Kotlin 2.1.20"
- **State:** Closed. Created 2025-03-21, closed 2025-05-30, 28 comments.
- **Corroboration:** #148 (2.1.21), #187 (2.4.0; opened 2026-05-18, closed 2026-06-24, a user reports being "severely blocked"), #205 (2.4.20; 2026-08-13 to 2026-09-25), #213 (2.5, open 2026-11-03).
- **Symptom:** "Error: SKIE 0.10.1 does not support Kotlin 2.1.20."
- **Root cause:** Confirmed: SKIE is a compiler plugin tied to specific Kotlin versions (SKIE docs).
- **2.5.0 status:** PR #215 "Add support for Kotlin 2.5.0" merged 2026-12-15, and 0.10.17 reached Maven Central the same day (re-checked). Its changelog page returned Not Found, so 2.5.0 support in that artifact is likely but not confirmed by release notes.
- **Workaround:** Wait, or use a preview build.
- **Already solved?** SKIE reports it at build time with the supported list. KMP-NativeCoroutines v1.0.8 (2026-12-03) moved to Kotlin 2.5.0.
- **Evidence:** Strong; recurs with each Kotlin release checked.
- **Reproducibility:** High. A version pin.
- **Static:** Yes, from `libs.versions.toml`, but needs a maintained version map.
- **BridgeCheck value:** Medium. Useful as "can I upgrade?", duplicate as a build-time error.

### INT-04 Enums and sealed classes are not exhaustive in Swift
- **Source:** KT-48068, https://youtrack.jetbrains.com/issue/KT-48068, "Add typed ordinal for enums bridged to Obj-C?"
- **State:** Open. Created 2021-08-04, 34 votes. Sealed counterpart: KT-45204 (Open, 16 votes).
- **Symptom:** Switches on Kotlin enums need a `default` case.
- **Root cause:** Documented: ObjC export exposes them as classes, not Swift enums.
- **Already solved?** Yes, by SKIE and by Swift export (`sealedType()`, native enums). JetBrains commented that experimental ObjC enum support arrives in 2.3.20 (KT-83014).
- **Evidence:** Strong as a demand signal; it is a limitation, not a failure.
- **Reproducibility:** High. **Static:** Yes, from the header.
- **BridgeCheck value:** Low.

### INT-05 Default arguments are lost
- **Source:** KT-38685, https://youtrack.jetbrains.com/issue/KT-38685, "Generate overloaded obj-c functions for functions with default parameter values"
- **State:** Open. Created 2020-04-30, 63 votes.
- **Root cause:** Objective-C has no default arguments.
- **Already solved?** By SKIE, off by default because of overhead. Swift export handling was not verified.
- **Evidence:** Strong demand. **Reproducibility:** High. **Static:** Kotlin source only.
- **BridgeCheck value:** Low.

### INT-06 Swift export silently omits suspend functions
- **Source:** KT-92018, https://youtrack.jetbrains.com/issue/KT-92018, "Swift Export: no warning when suspend declarations are skipped without kotlinx-coroutines-core"
- **State:** Submitted (open). Created 2026-11-24, 0 votes.
- **Affected:** 2.4.0, 2.4.20, 2.5.0-RC, 2.5.20-Beta1.
- **Symptom:** "error: cannot find 'plainLen' in scope"
- **Root cause:** Reporter names the commit that removed the warning; no JetBrains reply seen.
- **Workaround:** Add and export `kotlinx-coroutines-core`.
- **Already solved?** Not yet; it is a bug that may simply be fixed.
- **Evidence:** Moderate (one precise report).
- **Reproducibility:** High. **Static:** Yes. Swift export configured, public suspend functions, no coroutines dependency.
- **BridgeCheck value:** Medium but possibly short-lived.

### Generics erasure
No strong individual issue was found in the searches run. Docs confirm that ObjC generics exist only on classes, not interfaces or functions, so information is lost. SKIE preserves `Flow<T>` type arguments. Documented limitation, no failure evidence collected.

## Supporting and context material

#### Supplementary (read, not counted)
- https://github.com/justsoft/video_thumbnail/issues/174 (open, 2024-11-11, 15 reactions): `Namespace not specified` with an unmaintained plugin. AGP 8.0 requires `namespace`. The error is clear and links to docs. **Low value.**
- https://github.com/gradle/gradle/issues/35204 (closed, 2025-10-02): Kotlin fell back to JVM 24 target on JDK 25 with Gradle 9.1.0. A Gradle member said the warning comes from KGP. Shows that "Gradle supports JDK X" does not mean "Kotlin can target X".

### Context: CocoaPods trunk is read-only
- **Sources:** https://blog.cocoapods.org/CocoaPods-Specs-Repo/ (2024-11-30, updated May 2025) and https://blog.cocoapods.org/ ("Trunk is now read-only", with an edit dated 2026-12-04). Planned date: 2026-12-02. The later post confirms the switch and mentions a few emergency updates.
- **Effect:** Existing builds keep working; no new versions through trunk. Private spec repos are unaffected.
- **Firebase:** https://firebase.google.com/docs/ios/cocoapods-deprecation : stops publishing new versions to CocoaPods in October 2026, Firebase 12 is the last major there, and mixing CocoaPods and SPM in one target can cause build errors.
- **This is policy, not a failure report.** No specific issue proving a breakage caused by the switch. A "this pod is frozen" notice could be useful, but demand for it is unproven.

### Considered, not counted
- https://github.com/invertase/firestore-ios-sdk-frameworks/issues/79 (closed, 2023-11-12, 94 comments): undefined `FirebaseSharedSwift` symbols from 10.17.0. A maintainer traced it to a prebuilt binary clashing with another pod's transitive dependency. Real, but very package-specific.
- https://github.com/ReactiveX/RxSwift/issues/2667 (closed, 2025-06-12): RxSwift 6.7.1 to 6.9.0 XCFrameworks failed `codesign --verify`; a wrong zip was later replaced. `codesign` already detects it.

### Added during design review

- **KT-74836** (https://youtrack.jetbrains.com/issue/KT-74836), "Native: compiler doesn't embed linker options from arguments to the static output". Open; created 2025-01-30; 2 votes. Supports the mechanism behind KMP-07: linker options set on the Gradle side do not reach a static framework.

## Official compatibility facts

### Android


**AGP -> minimum Gradle** (https://developer.android.com/build/releases/about-agp, updated 2026-12-22)

| AGP | Gradle | AGP | Gradle |
|---|---|---|---|
| 9.5 | 9.6.0 | 8.11 | 8.13 |
| 9.4 | 9.6.0 | 8.10 | 8.11.1 |
| 9.3 | 9.5.0 | 8.9 | 8.11.1 |
| 9.2 | 9.4.1 | 8.8 | 8.10.2 |
| 9.1 | 9.3.1 | 8.7 | 8.9 |
| 9.0 | 9.1.0 | 8.6 / 8.5 | 8.7 |
| 8.13 / 8.12 | 8.13 | 8.4 / 8.3 / 8.2 | 8.6 / 8.4 / 8.2 |

8.1 and 8.0 need Gradle 8.0.

**API level -> minimum AGP** (same page): 37.2 -> 9.4.0; 37.1 -> 9.3.1; 37.0 -> 9.1.1; 36.1 -> 8.13.0; 36 -> 8.9.1; 35 -> 8.6.0; 34 -> 8.1.1.

**AGP -> JDK:** AGP 8.0 requires JDK 17 (https://developer.android.com/build/releases/agp-8-0-0-release-notes). AGP 9.5 minimum and default are still 17 (https://developer.android.com/build/releases/agp-9-5-0-release-notes); default NDK 28.2.13676358.

**JDK -> Gradle, for running Gradle** (https://docs.gradle.org/current/userguide/compatibility.html, version 9.9.4)

| Java | Gradle | Java | Gradle |
|---|---|---|---|
| 17 | 7.3+ | 24 | 8.14+ |
| 21 | 8.5+ | 25 | 9.1.0+ |
| 22 | 8.8+ | 26 | 9.4.0+ |
| 23 | 8.10+ | 27 | 9.8.0+ |

Gradle 9.9.4 needs JVM 17-27; Java 8-16 stop at 8.14.x. Toolchain support differs (e.g. Java 21: 8.4). Embedded Kotlin: 2.0.21 from 8.12, 2.2.0 from 9.0.0, 2.3.0 from 9.4.0, 2.4.21 from 9.9.0. Gradle states it is tested with AGP 9.0 through 9.5.0-alpha10.

**KGP -> fully supported Gradle / AGP** (https://kotlinlang.org/docs/gradle-configure-project.html)

| KGP | Gradle | AGP |
|---|---|---|
| 2.5.0 | 8.14-9.8.1 | 8.8.2-9.4.1 |
| 2.4.20-2.4.21 | 7.6.3-9.7.0 | 8.5.2-9.3.1 |
| 2.4.0-2.4.10 | 7.6.3-9.5.0 | 8.5.2-9.1.0 |
| 2.3.20-2.3.21 | 7.6.3-9.3.0 | 8.2.2-9.0.0 |
| 2.3.10 | 7.6.3-9.0.0 | 8.2.2-9.0.0 |
| 2.3.0 | 7.6.3-9.0.0 | 8.2.2-8.13.0 |
| 2.2.20-2.2.21 | 7.6.3-8.14 | 7.3.1-8.11.1 |
| 2.2.0-2.2.10 | 7.6.3-8.14 | 7.3.1-8.10.0 |
| 2.1.20-2.1.21 | 7.6.3-8.12.1 | 7.3.1-8.7.2 |
| 2.0.0 | 6.8.3-8.5 | 7.1.3-8.3.1 |

The maximum is **soft**: Kotlin says newer Gradle/AGP can be used, with possible deprecation warnings or missing features. Only the minimum should be an error.

**Kotlin -> AGP for D8/R8** (https://developer.android.com/build/kotlin-support, updated 2026-07-06): 2.4 -> 8.5.2+; 2.3 -> 8.2.2-8.13; 2.2 -> 7.3.1-8.10; 2.1 -> 7.4.2-8.7.2; 2.0 -> 7.4.2-8.3. No 2.5 row yet.

**Compose** (https://developer.android.com/jetpack/androidx/releases/compose-kotlin, updated 2026-10-29): Kotlin 2.0+ uses the Compose Compiler Gradle plugin. Legacy rows include 1.5.15 -> 1.9.25, 1.5.10 -> 1.9.22, 1.4.8 -> 1.8.22, 1.3.2 -> 1.7.20.

**AGP 9 built-in Kotlin** (https://developer.android.com/build/migrate-to-built-in-kotlin, https://developer.android.com/build/releases/agp-9-0-0-release-notes)
- On by default from 9.0; `kotlin-android` must go, `kotlin-kapt` is incompatible (`com.android.legacy-kapt` replaces it), and the KMP plugin can no longer be combined with `com.android.library`/`application`.
- AGP 9.0-9.5 silently raises KGP below 2.2.10 to 2.2.10, so the *declared* version may not be the *effective* one.

**AGP 9.6** (https://developer.android.com/build/releases/agp-9-6-0-release-notes): Gradle 9.9.3 minimum; KGP below 2.2.10 fails resolution; default KGP 2.5.0. Google Maven's index showed 9.6.0-rc01 and 9.5.3 as the newest 9.6 and 9.5 versions, so 9.6 was not yet stable.

**16 KB pages** (https://developer.android.com/guide/practices/page-sizes, updated 2026-12-09): required for apps targeting API 35+ on 64-bit devices on Google Play. The page says non-compliant *updates* are blocked from **2027-02-01**; the issues above cite 2025-11-01. Recommends AGP 8.5.1+ and NDK r28+. Also requires suitable GNU_RELRO alignment, so checking LOAD segments alone is not enough.

**Kotlin binary compatibility** (https://kotlinlang.org/docs/kotlin-evolution-principles.html): newer compilers read older binaries; reading one release ahead mostly works but is not guaranteed.

**Stdlib merge** (https://kotlinlang.org/docs/whatsnew18.html): jdk7/jdk8 artifacts merged into `kotlin-stdlib` in 1.8.0.

**Gradle Doctor** (https://runningcode.github.io/gradle-doctor/, 0.12.0): listed features are build speed, cache, GC, `JAVA_HOME` and Rosetta checks. No version-compatibility check is listed. As a Gradle plugin it cannot run when Gradle itself fails to start.

### Gaps and conflicts
- issuetracker.google.com returned only a sign-in/JavaScript shell to a plain fetch, so 351313880 (CameraX) and 476745201 (DataStore), cited in GitHub comments, were **not verified**.
- YouTrack links quoted in issues were not opened.
- The matrices are maintained separately and lag each other: KGP 2.5.0 tops out at AGP 9.4.1, while Google's own sample pairs AGP 9.5.0 with Kotlin 2.5.0. BridgeCheck needs dated, source-linked data and must treat "newer than the table" as *unknown*, not broken.

### Kotlin Multiplatform


**Compatibility table** (https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html):

| Kotlin | Gradle | AGP | Xcode |
|---|---|---|---|
| 2.5.0 | 8.14–9.8.1 | 8.8.2–9.4.1 | 27.0 |
| 2.4.20–2.4.21 | 7.6.3–9.7.0 | 8.5.2–9.3.1 | 26.4 |
| 2.4.0–2.4.10 | 7.6.3–9.5.0 | 8.5.2–9.1.0 | 26.4 |
| 2.3.20–2.3.21 | 7.6.3–9.3.0 | 8.2.2–9.0.0 | 26.0 |
| 2.3.10 | 7.6.3–9.0.0 | 8.2.2–9.0.0 | 26.0 |
| 2.3.0 | 7.6.3–9.0.0 | 8.2.2–8.13.0 | 26.0 |
| 2.2.21 | 7.6.3–8.14 | 7.3.1–8.11.1 | 26.0 |
| 2.2.20 | 7.6.3–8.14 | 7.3.1–8.11.1 | 16.4 |
| 2.2.0–2.2.10 | 7.6.3–8.14 | 7.3.1–8.10.0 | 16.3 |
| 2.1.21 | 7.6.3–8.12.1 | 7.3.1–8.7.2 | 16.3 |
| 2.1.20 | 7.6.3–8.11 | 7.4.2–8.7.2 | 16.0 |
| 2.1.0–2.1.10 | 7.6.3–8.10* | 7.4.2–8.7.2 | 16.0 |
| 2.0.21 | 7.5–8.8* | 7.4.2–8.5 | 16.0 |
| 2.0.20 | 7.5–8.8* | 7.4.2–8.5 | 15.3 |
| 2.0.0 | 7.5–8.5 | 7.4.2–8.3 | 15.3 |
| 1.9.20 | 7.5–8.1.1 | 7.4.2–8.2 | 15.0 |

\* The page footnotes `withJava()` deprecation warnings on Gradle 8.7+. The Xcode column is one version, not a range; KGP treats a newer Xcode as untested (WARNING), not as a failure.

- **Swift export** (https://kotlinlang.org/docs/native-swift-export.html): Beta in 2.5.0, Alpha in 2.4.0. Needs Kotlin 2.5.0+, Xcode 16+, and iOS/tvOS 18, macOS 15, watchOS 11 or later. Docs recommend ObjC interop for lower deployment targets or CocoaPods projects.
- **Direct integration** (https://kotlinlang.org/docs/multiplatform/multiplatform-direct-integration.html): script before Compile Sources, "Based on dependency analysis" off, sandboxing off, `KOTLIN_FRAMEWORK_BUILD_TYPE` for custom configurations. The task registers only if `binaries.framework` is declared.
- **SwiftPM import:** the 2.5.0 what's-new page (https://kotlinlang.org/docs/whatsnew25.html) says Beta; the feature page (https://kotlinlang.org/docs/multiplatform/multiplatform-spm-import.html) still says Alpha. It lists undefined symbols and duplicate classes as known issues with dynamic frameworks and suggests `isStatic = true`. That advice, followed in a project using SQLDelight, leads into KMP-07 **[inference]**.
- **Targets** (https://kotlinlang.org/docs/native-target-support.html): deprecated Apple targets are `macosX64`, `watchosX64`, `tvosX64` (from 2.3.20) and `watchosArm32` (from 2.4.20). `iosX64` is Tier 3.
- **SQLDelight `linkSqlite`:** https://sqldelight.github.io/sqldelight/latest/multiplatform_sqlite/gradle/
- **SKIE compatibility:** https://skie.touchlab.co/intro states Kotlin 2.0.0 to 2.4.10 (page dated 27 Jul 2026, so behind the releases).
- **KGP diagnostics source:** https://github.com/JetBrains/kotlin/blob/v2.5.0/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/plugin/diagnostics/KotlinToolingDiagnostics.kt

**KGP already reports:** script sandboxing; missing Xcode architecture (2.4.0+); Xcode newer than tested; unknown framework build type; XCFramework name mismatch; removed targets; unsupported host; Swift export deployment target too low; SwiftPM linkage package not integrated; pods with embedAndSign. The sandboxing, architecture and deployment-target checks run as part of the Xcode-driven Gradle build, so they appear only once that build runs.

## Experiments actually run (Xcode 26.1, Swift 6.2.1, Intel Mac)

All in a temporary directory (not committed). No Xcode project was built and no simulator or device was used.

**EXP-1, platform mismatch.** Built `foo.c` as arm64 static libraries for iOS and iOS Simulator.
- `lipo -info` printed `architecture: arm64` for **both**: it cannot tell them apart.
- `otool -l libfoo.a | grep -A4 LC_BUILD_VERSION` showed `platform 2` (device) vs `platform 7` (simulator).
- `vtool -show-build` worked on a `.o` (`platform IOS`) but **failed on the `.a`**: "file is not mach-o".
- Linking the device library for the simulator gave: `building for 'iOS-simulator', but linking in object file (…) built for 'iOS'`.
- `lipo -create` refused to combine the two arm64 libraries.
- `plutil -convert json -o - X.xcframework/Info.plist` listed `SupportedPlatform`, `SupportedPlatformVariant` (only on the simulator slice) and `SupportedArchitectures`.
- After I put the device library in the simulator slice, the plist still said `simulator` while `otool` said `platform 2`. The plist can be wrong; check the binary too.

**EXP-2, misleading Swift message.** Took a library-evolution `.swiftinterface` and edited its header to claim Swift 5.9.
- Header change only: `swiftc -typecheck` succeeded (exit 0). An older version alone is not a failure.
- Plus one invalid declaration: the real error (`no type named 'Missing' in module 'G'`) came first, then `failed to build module 'G'; this SDK is not supported by the compiler…`.
- This is a synthetic edit, not a real old-compiler artifact.
- `xcodebuild -create-xcframework` refused a Swift framework with no interface: `No 'swiftinterface' files found`.

**EXP-3, duplicate classes.** Two dylibs defining ObjC class `Dup` linked cleanly (exit 0). Running printed `Class Dup is implemented in both …`. `nm -gU` showed `_OBJC_CLASS_$_Dup` in both. A Swift class not derived from NSObject had **no** defined `_OBJC_CLASS_$_` symbol; it showed as `_$s1G7GreeterCN` / `…CMa`.

**EXP-4, static vs dynamic.** XCFrameworks wrapping a static and a dynamic `Foo.framework` had identical `Info.plist` contents. `file` separated them: `current ar archive` vs `dynamically linked shared library`. `otool -L` listed the `@rpath/Foo.framework/Foo` dependency.

**EXP-5, checksum.** `swift package compute-checksum Both.zip` equalled `shasum -a 256 Both.zip`.

**ARCH-EXP-1, `xcodebuild` side effects.** On a small hand-written project, `xcodebuild -list` and `-showBuildSettings` wrote into the project folder and DerivedData, and `-list` resolved a remote package. Details are in [the architecture](../architecture.md#5-read-only-strategy).
