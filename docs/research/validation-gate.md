# Validation gate (VAL-01)

Checked 2026-12-24. Rule applied: [roadmap, section 3](../implementation-roadmap.md#3-validation-gate). Related: [evidence catalog](evidence-catalog.md), [competitor analysis](competitor-analysis.md), [diagnostics catalog](../diagnostics-catalog.md), [architecture](../architecture.md).

## 1. Result

**NO-GO. 4 of 18 cases are wins; at least 6 are needed. Only 1 of the 4 is confirmed.** Of the two key Gradle–Xcode cases, KMP-07 is a projected win and KMP-06 is not a win.

Under the roadmap rule, work stops here and the CLI foundation does not start, unless the owner overturns the decision. Section 6 shows how far the result depends on judgement: a more literal reading of the rule would pass it. An independent review (section 9) kept every verdict.

**Update:** KMP-07 and KMP-06 were later reproduced on an Intel Mac ([section 11](#11-reproduction-experiment)). Sections 1 to 10 are kept as recorded at the time of the gate, so their statements that nothing was built, and some details about these two cases, are superseded there. **The verdict and scores are unchanged.**

**Owner decision (2026-12-24): NO-GO accepted.** No implementation will follow.

## 2. Method

A case is a **win** only if all three are true:

1. The output gives a cause, file or next action that the native message does not.
2. The evidence catalog supports it.
3. It needs no fact that the documented detection method cannot obtain.

Applied strictly:

- Nicer wording, or value a developer already gets from the native message plus the page it links, is not a win.
- Only MVP rules count. A case covered by a "Later" rule, or by none, produces no output and cannot win. This is a reading of the roadmap, not its exact words; section 6 shows the effect.
- The case is judged as it was reported, not as a more convenient variant. Exceptions are stated.
- In doubt, the verdict is NO WIN.

**Evidence grade**, for wins only. *Confirmed*: the native message and the detection facts were checked against a primary source, and the failure is shown on current tool versions. *Projected*: an argument on paper; the unverified part is named.

**Sources read for this gate:** the original issues; Kotlin Gradle plugin (KGP) diagnostics source at v2.2.0 to v2.5.0; Kotlin/Native runtime and compiler source at v2.4.21 and v2.5.0; Swift 6.4.4 compiler source and test; SQLDelight 2.4.1 docs and plugin source; the Gradle and Kotlin compatibility tables.

**Closest rival.** "KMS" below means [kmp-mobile-skills at `1ee9d19`](https://github.com/Kushpawan/kmp-mobile-skills/tree/1ee9d1976caa3ec52d2ddd05958616fca9e98fc2). Read: the rules in `toolchain_report.py` ("report", dated 2026-12-03) and the triage `error-catalog.md` ("catalogue"). Its SQLite, umbrella-framework and XCFramework pages were searched for these cases. The script was not run. KMS does not decide a verdict, because the rule compares with the native message, but it shows what is already free.

**Environments.** Two separate machines: an Intel office Mac (Xcode 26.1, JDK 23; no system Gradle or `kotlinc`) and a personal Apple silicon MacBook (M1 Max). This work used only the Intel Mac. **Nothing here is verified on Apple silicon.**

**Fixtures.** None is committed. EXP-1 to EXP-5 ran in temporary directories on the Intel Mac and were not kept, so they must be rebuilt. "Designed" means described in the roadmap but not built.

**Proposed output** is the exact text BridgeCheck would print. Names and line numbers are illustrative.

## 3. Android and Gradle cases

### AND-01: Gradle cannot run on the installed JDK

1. **Failure:** Gradle 8.14.3 fails on Java 25. [gradle/gradle#35111](https://github.com/gradle/gradle/issues/35111)
2. **Diagnosed today by:** recognising that class file major 69 means Java 25, then reading the Gradle matrix.
3. **Native output:** "Unsupported class file major version 69", prefixed by a "BUG! exception in phase 'semantic analysis'" line (issue, 8.14.3). It names neither the JDK, Gradle's limit nor a fix. KMS catalogue lists the message with the fix; the report has no rule comparing Gradle with the JDK.
4. **BridgeCheck inspects (BC-AND-001):** `gradle-wrapper.properties`, daemon JVM criteria, `org.gradle.java.home`, `JAVA_HOME`, `PATH`, and the JDK `release` file.
5. **Proposed output:**
   ```
   UNSUPPORTED BC-AND-001  Gradle 8.14.3 does not support running on Java 25
     gradle/wrapper/gradle-wrapper.properties:3  gradle-8.14.3-bin.zip
     JDK 25 selected by JAVA_HOME
     Gradle's matrix lists Java 25 from Gradle 9.1.0 (read 2026-12-24).
     Next: run Gradle on Java 17 to 24, or use Gradle 9.1.0 or newer.
   ```
6. **Type:** deterministic table lookup. Which JDK is used is an inference when it comes from `JAVA_HOME` or `PATH`.
7. **False positive:** Gradle 8.14.4 with Java 25 is outside the matrix, but the reporter says it works. **False negative:** an IDE or CI step that uses another JDK; a Gradle version newer than the data.
8. **Environment:** check and reproduction on Linux, Intel macOS or Apple silicon macOS.
9. **Fixture:** designed, not built (FX-01). Needs JDK 25.

**Verdict: WIN (projected).** It adds the cause, the file and the action, at a point where no Gradle plugin can report. Gradle's own startup check, at v8.14.3 and v9.9.4, tests only for a Java version that is too old. Unverified: not reproduced here, and the newest 8.x release reportedly no longer fails for the reported pair. The reporter already knew the cause; the issue was a support request.

### AND-06: Library compiled with a newer Kotlin

1. **Failure:** an ads SDK update brings Kotlin 2.3.0 metadata into a 2.1.0 project. [react-native-google-mobile-ads#863](https://github.com/invertase/react-native-google-mobile-ads/issues/863)
2. **Diagnosed today by:** reading the JAR name in the error, then running `dependencyInsight`.
3. **Native output:** "binary version of its metadata is 2.3.0, expected version is 2.1.0" (issue, Kotlin 2.1). The line also gives the JAR path, `play-services-ads-25.4.0-api.jar`. KMS catalogue gives cause and fix.
4. **BridgeCheck inspects:** nothing in the MVP. BC-AND-003 is "Later" and needs a build log.
5. **Proposed output:** none.
6. **Type:** a later log rule would be deterministic.
7. **False positive:** none now; later, a mismatch deliberately suppressed by a compiler flag. **False negative:** every case, because no rule runs.
8. **Environment:** reproduction on any of the three. No Apple tools needed.
9. **Fixture:** feasible, not designed as an FX entry and not built.

**Verdict: NO WIN.** No MVP rule. The message already names the artifact and both versions.

### AND-07: Build logic uses Gradle's embedded Kotlin

1. **Failure:** Hilt plugin 2.57 fails in build logic although the project uses Kotlin 2.2.0. [google/dagger#4848](https://github.com/google/dagger/issues/4848)
2. **Diagnosed today by:** working out that `kotlin-dsl` uses Gradle's own Kotlin. Users in the thread found this by discussion.
3. **Native output:** "binary version of its metadata is 2.2.0, expected version is 2.0.0" (issue). It does not mention build logic. KGP 2.3.0 and newer has `DeprecatedKotlinVersionKotlinDsl`, which explains the embedded Kotlin version, but for modules that combine `kotlin-dsl` with a different KGP; it is absent at v2.2.21. KMS has only the generic entry.
4. **BridgeCheck inspects:** nothing in the MVP. BC-AND-003 is "Later".
5. **Proposed output:** none.
6. **Type:** a later rule would be deterministic from a log, heuristic from project files.
7. **False positive:** none now; later, the version split is normal by itself. **False negative:** every case.
8. **Environment:** reproduction on any of the three.
9. **Fixture:** feasible, not built.

**Verdict: NO WIN.** No MVP rule. This is a real gap in the native message and the strongest case outside the MVP.

### AND-08: AGP 9 built-in Kotlin and `kotlin-android`

1. **Failure:** a Capacitor plugin fails to sync on AGP 9.1.1. [capacitor-filesystem#79](https://github.com/ionic-team/capacitor-filesystem/issues/79)
2. **Diagnosed today by:** searching the message; the [Android migration page](https://developer.android.com/build/migrate-to-built-in-kotlin) lists it with the fix.
3. **Native output:** "Cannot add extension with name 'kotlin'" (issue). The same output names the build file, line 29 and the `kotlin-android` plugin. KGP from v2.2.20 has a clearer fatal: the plugin "is no longer required for Kotlin support since AGP 9.0", with file and fix. KMS report flags `androidTarget` under AGP 9, not `kotlin-android`.
4. **BridgeCheck inspects:** BC-AND-002, conditional on this gate: AGP version, plugin IDs in every build file, `android.builtInKotlin`.
5. **Proposed output:**
   ```
   WARNING BC-AND-002  AGP 9.1.1 already provides Kotlin; 1 module applies kotlin-android
     node_modules/@capacitor/filesystem/android/build.gradle:29
     Next: remove the plugin, or set android.builtInKotlin=false temporarily.
   ```
6. **Type:** deterministic for literals; heuristic with convention plugins.
7. **False positive:** opt-out set outside the project's `gradle.properties`. **False negative:** plugin applied by a binary convention plugin; `node_modules` not installed or not scanned.
8. **Environment:** check on any of the three. Reproduction needs the Android SDK, on any of the three.
9. **Fixture:** designed, not built (FX-09).

**Verdict: NO WIN.** Current KGP names the plugin, file, cause and fix. Only a list of all modules before the upgrade is new. BC-AND-002 therefore does not enter the MVP.

## 4. iOS cases

### IOS-01: Vendor binary has no arm64 simulator slice

1. **Failure:** Google Maps SDK does not link for the simulator on Apple silicon. [google-maps-ios-utils#355](https://github.com/googlemaps/google-maps-ios-utils/issues/355)
2. **Diagnosed today by:** the linker error plus Apple's [TN3117](https://developer.apple.com/documentation/technotes/tn3117-resolving-build-errors-for-apple-silicon).
3. **Native output:** "building for iOS Simulator, but linking in object file built for iOS" (issue, 2021), followed by the file path and architecture. EXP-1 got the same class of message on Xcode 26.1. KMS catalogue lists it with the fix.
4. **BridgeCheck inspects (BC-IOS-001):** `*.xcframework/Info.plist` and `otool -l` on each slice.
5. **Proposed output:** none for the reported case. The file was a plain `Pods/GooglePlaces/Frameworks/GooglePlaces.framework`, and the documented method reads only XCFrameworks. For an XCFramework it would print:
   ```
   WARNING BC-IOS-001  Vendor.xcframework has no arm64 iOS Simulator slice
     slices: ios-arm64
     Next: ask the vendor for a build with that slice.
   ```
6. **Type:** deterministic.
7. **False positive:** device-only SDKs that are intentional; Intel Macs do not need the slice. **False negative:** plain `.framework` and `.a` files, which is this case.
8. **Environment:** plist part on any of the three; binary part on either macOS. The original failure needs Apple silicon. EXP-1 cross-linked the same error on Intel.
9. **Fixture:** FX-04 was run once as EXP-1 and not kept; it must be rebuilt.

**Verdict: NO WIN.** The rule does not read the reported file type, and the linker already names the file, platform and architecture.

### IOS-04: Misleading "SDK is not supported by the compiler" (Lottie)

1. **Failure:** Lottie's XCFramework fails with Xcode 14.3 betas. [lottie-ios#1963](https://github.com/airbnb/lottie-ios/issues/1963)
2. **Diagnosed today by:** scrolling up to the first error inside a `.swiftinterface`. In the issue this took a compiler engineer, four weeks after the report.
3. **Native output:** "this SDK is not supported by the compiler", then "Please select a toolchain which matches the SDK". The text is unchanged in [Swift 6.4.4 source](https://github.com/swiftlang/swift/blob/swift-6.4.4-RELEASE/include/swift/AST/DiagnosticsSema.def). The compiler emits it when an interface from a different compiler version fails to build for any reason. The real error is printed separately, earlier. KMS has no entry for this message, only a general "find the first real error" step.
4. **BridgeCheck inspects (BC-IOS-004):** a build log passed with `--log`.
5. **Proposed output:**
   ```
   FAILURE BC-IOS-004  Module 'Lottie' failed because of an error in its interface file
     xcode.log:412  Lottie.swiftmodule/arm64-apple-ios.swiftinterface:260:17: error: 'MainActor' is only available in iOS 13.0 or newer
     xcode.log:415  "this SDK is not supported by the compiler" is a result of line 412.
     The log does not show that a different Swift version alone is the cause.
     Next: report line 412 to the vendor, or use the source package.
   ```
6. **Type:** deterministic for a log that holds both lines for the same module. The module must be read from the `.swiftmodule` folder, because the file itself is named after the architecture.
7. **False positive:** interleaved logs from parallel builds linking the wrong pair. **False negative:** logs shortened by a formatter, or Xcode's issue list copied instead of the full log; the result is then `NOT_DETERMINABLE`.
8. **Environment:** check on any of the three. Reproduction on either macOS.
9. **Fixture:** FX-07 was run once as EXP-2 and not kept; it is small and must be rebuilt.

**Verdict: WIN (confirmed).** It replaces a wrong instruction with the real cause and its line. [Swift's own test](https://github.com/swiftlang/swift/blob/swift-6.4.4-RELEASE/test/ModuleInterface/unbuildable.swift) at 6.4.4 expects this exact pair of errors, and EXP-2 showed it on Swift 6.2.1. Limits: both are synthetic interfaces compiled directly, not a vendor binary in an Xcode log, and the original Lottie defect is fixed.

### IOS-05: Same message, Firebase zip XCFrameworks

1. **Failure:** `FirebaseCoreInternal` fails to build with Xcode 15.0. [firebase-ios-sdk#11947](https://github.com/firebase/firebase-ios-sdk/issues/11947)
2. **Diagnosed today by:** nobody diagnosed it. The reporter moved to SwiftPM.
3. **Native output:** the same message as IOS-04 (issue, Swift 5.9). No earlier interface error was posted. KMS has no entry.
4. **BridgeCheck inspects (BC-IOS-004):** a log passed with `--log`.
5. **Proposed output,** from what the issue contains:
   ```
   NOT_DETERMINABLE BC-IOS-004  Underlying error not found for 'FirebaseCoreInternal'
     The message often follows an earlier .swiftinterface error, which this log does not contain.
     Next: pass the full build log.
   ```
6. **Type:** deterministic, but without an answer here.
7. **False positive:** low, as nothing is claimed. **False negative:** this case, unless the full log holds the cause.
8. **Environment:** check on any of the three. Reproduction on either macOS, but this case cannot be reproduced from the issue.
9. **Fixture:** not feasible for this case. The message class shares FX-07.

**Verdict: NO WIN.** The real cause is unknown, so no added cause can be shown. "Pass the full log" is not enough.

### IOS-06: Binary-only package is not embedded

1. **Failure:** an app using lottie-spm crashes on devices; simulator and tests work. [swift-package-manager#6069](https://github.com/swiftlang/swift-package-manager/issues/6069)
2. **Diagnosed today by:** running on a device, reading the dyld error, then checking which package product the app target uses.
3. **Native output:** the build prints nothing. The issue only mentions a "dyld file not found error", but the report it links, [lottie-ios#2233](https://github.com/airbnb/lottie-ios/issues/2233), gives the text: "Library not loaded: @rpath/Lottie.framework/Lottie". KMS lists that message with the "Embed & Sign" fix.
4. **BridgeCheck inspects (BC-IOS-002):** a device `.app` or `.xcarchive` passed with `--app`, using `otool -L` and `otool -l`.
5. **Proposed output:**
   ```
   FAILURE BC-IOS-002  Lottie.framework is needed at launch but is not in the app
     needed by: MyApp.app/MyApp (@rpath/Lottie.framework/Lottie, not weak)
     looked in: MyApp.app/Frameworks
     The build can succeed and the app still crash at launch.
     Next: embed it. If it comes from a package used by another framework, add that package to the app target too.
   ```
6. **Type:** deterministic for the missing file. The package advice is conditional, because the `.app` does not show where the library came from.
7. **False positive:** weak, system and Swift runtime libraries; extensions using the host app's frameworks. **False negative:** libraries opened with `dlopen`; no built app supplied, which is the default.
8. **Environment:** check on either macOS; `NOT_DETERMINABLE` on Linux. Reproduction needs macOS and a physical device.
9. **Fixture:** designed, partly run (FX-05; EXP-4 read load commands only). No `.app` was made.

**Verdict: WIN (projected).** Every signal before a device run is green, and this finds the missing file in the build output or CI. The reporter of lottie-ios#2233 found the cause in this way, by seeing that `Lottie.framework` was absent from the built app. Unverified: the failure on Xcode 26 or 27, and the rule on a real app. The value is mainly timing: after the crash, dyld names the same library. The advice does not cover the case as first opened, where Xcode did not offer the binary-only package for embedding.

### IOS-08: Library not loaded after a CocoaPods upgrade (Facebook)

1. **Failure:** crash at launch after moving to SDK 15.0.0. [facebook-ios-sdk#2121](https://github.com/meta/facebook-ios-sdk/issues/2121)
2. **Diagnosed today by:** the dyld message. Some users then found the generated Pods script no longer copied the framework.
3. **Native output:** "Library not loaded: @rpath/FBSDKCoreKit.framework/FBSDKCoreKit", with a "Reason: tried:" list of paths (issue, iOS 15.4 simulator among others). KMS lists the message with the embed fix.
4. **BridgeCheck inspects (BC-IOS-002):** a built app passed with `--app`. The generated Pods script is not an input.
5. **Proposed output:**
   ```
   FAILURE BC-IOS-002  FBSDKCoreKit.framework is needed at launch but is not in the app
     needed by: MyApp.app/MyApp
     Next: embed the framework in the app target.
   ```
6. **Type:** deterministic.
7. **False positive:** as IOS-06. **False negative:** as IOS-06; also the reason the framework was not copied.
8. **Environment:** check on either macOS. Reproduction on either macOS; the simulator is enough.
9. **Fixture:** not feasible for this SDK case. The class shares FX-05, designed and not completed.

**Verdict: NO WIN.** dyld already names the library, at the first launch and in the simulator. The script defect users suspected is outside the detection method, and the proposed fix gave some users a "Multiple commands produce" error.

### IOS-10: Dependency duplicated in a framework and the app

1. **Failure:** a dependency is inside an XCFramework and also in the app. [swift-package-manager#4414](https://github.com/swiftlang/swift-package-manager/issues/4414)
2. **Diagnosed today by:** the runtime console warning.
3. **Native output:** "Class XXX is implemented in both X and Y" (issue; EXP-3 saw it on Xcode 26.1). It names the class and both binaries. KMS mentions it for dynamic Kotlin frameworks with SwiftPM import.
4. **BridgeCheck inspects:** nothing in the MVP. BC-IOS-005 is "Later".
5. **Proposed output:** none.
6. **Type:** a later symbol comparison would be deterministic for Objective-C classes.
7. **False positive:** none now; later, harmless duplicates. **False negative:** every case; later, pure Swift classes.
8. **Environment:** either macOS for check and reproduction.
9. **Fixture:** run once as EXP-3 with two libraries, not kept.

**Verdict: NO WIN.** No MVP rule, and the message names both binaries.

## 5. KMP and interop cases

### KMP-01: User script sandboxing

1. **Failure:** `embedAndSign` cannot write into the app bundle. [KT-62745](https://youtrack.jetbrains.com/issue/KT-62745)
2. **Diagnosed today by:** the KGP error.
3. **Native output:** originally "Frameworks: Operation not permitted" (1.9.20-RC). KGP v2.1.0 to v2.5.0 has the fatal "User Script Sandboxing Enabled in Xcode Project", with the setting, value, daemon stop and a link. KMS catalogue agrees.
4. **BridgeCheck inspects:** nothing. The rule was rejected.
5. **Proposed output:** none.
6. **Type:** would be deterministic when the setting is present.
7. **False positive:** none now; an absent key would be ambiguous. **False negative:** every case.
8. **Environment:** a file check would run anywhere. Reproduction needs macOS: Apple silicon for Kotlin 2.5.0; Intel for 2.4.21 or older (expected, not tested).
9. **Fixture:** feasible, not designed or built.

**Verdict: NO WIN.** No rule, and KGP gives the full fix. Expected.

### KMP-02: Xcode asks for an architecture with no Kotlin target

1. **Failure:** the sample app does not build for an Apple silicon simulator. [KT-50616](https://youtrack.jetbrains.com/issue/KT-50616)
2. **Diagnosed today by:** the KGP error on Kotlin 2.4.0 or newer; on older versions, by comparing targets by hand.
3. **Native output:** originally "Task 'embedAndSignAppleFrameworkForXcode' not found in project ':shared'" (1.6.10). KGP from v2.4.0 has "Xcode Requested Architecture Not Configured in Gradle", with the missing targets and two fixes; [KT-91754](https://youtrack.jetbrains.com/issue/KT-91754) shows it firing. It is absent at v2.3.0. KMS catalogue covers the old message, but suggests other causes.
4. **BridgeCheck inspects:** nothing in the MVP. The candidate is deferred and has no rule ID.
5. **Proposed output:** none.
6. **Type:** would be heuristic: Gradle targets may come from loops or plugins.
7. **False positive:** none now. **False negative:** every case, including Kotlin 2.3.x and older.
8. **Environment:** a file check would run anywhere. Reproduction needs Apple silicon for the reported direction.
9. **Fixture:** feasible, not designed or built.

**Verdict: NO WIN.** No rule, and current KGP names the target and the fix.

### KMP-03: Intel Apple targets and hosts dropped

1. **Failure:** Kotlin 2.5.0 removes `macosX64`, `watchosX64` and `tvosX64`, and Intel Mac hosts. [KT-84955](https://youtrack.jetbrains.com/issue/KT-84955), [KT-92588](https://youtrack.jetbrains.com/issue/KT-92588)
2. **Diagnosed today by:** the KGP messages.
3. **Native output:** "does not support your current host platform: macos-x86_64", with a list of supported hosts; for targets, "The following removed Kotlin/Native targets were used in the project" and their names (v2.5.0 source). KMS report flags the targets before an upgrade.
4. **BridgeCheck inspects:** nothing in the MVP. BC-KMP-005 is "Later".
5. **Proposed output:** none.
6. **Type:** a later rule would be deterministic.
7. **False positive:** none now; later, flagging `iosX64`, which is not removed. **False negative:** every case.
8. **Environment:** a file check would run anywhere. The host failure needs an Intel Mac; the target failure can be shown on Apple silicon.
9. **Fixture:** a text fixture is feasible, not built.

**Verdict: NO WIN.** No MVP rule. KGP is clear, and a pre-upgrade check already exists in KMS.

### KMP-04: Xcode newer than Kotlin supports

1. **Failure:** cinterop fails with Xcode 16.3. [KT-76460](https://youtrack.jetbrains.com/issue/KT-76460)
2. **Diagnosed today by:** the KGP warning, the [compatibility table](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html) and the issue tracker.
3. **Native output:** "module '_stddef' requires feature 'found_incompatible_headers__check_search_paths'" (issue). KGP also has "Xcode Version Too High for Kotlin Gradle Plugin", with both versions; its only solution is how to hide the warning (v2.2.0 to v2.5.0). KMS report pairs Kotlin with Xcode, but its table starts at Kotlin 2.3.0 and does not name the Kotlin to move to.
4. **BridgeCheck inspects (BC-KMP-003):** Kotlin, Gradle and AGP versions, and `xcodebuild -version`.
5. **Proposed output,** with today's table and an assumed Kotlin 2.1.20, since the issue gives no version:
   ```
   WARNING BC-KMP-003  Xcode 16.3 is newer than Kotlin 2.1.20 was documented with (16.0)
     gradle/libs.versions.toml:2  kotlin = "2.1.20"
     Nearest documented set: Kotlin 2.1.21, Xcode 16.3, Gradle 7.6.3 to 8.12.1, AGP 7.3.1 to 8.7.2.
     Source: Kotlin compatibility guide, read 2026-12-24.
   ```
6. **Type:** deterministic lookup. Linking it to the later cinterop error would be a guess and is not claimed.
7. **False positive:** newer Xcode versions often work; the table is a tested limit. **False negative:** Kotlin set by a convention plugin; data older than the release.
8. **Environment:** check on any of the three; Linux needs `--xcode-version`. Reproduction needs macOS with Xcode 16.3; the fixture itself is text.
9. **Fixture:** designed, not built (FX-08).

**Verdict: NO WIN.** When the issue was filed, no released Kotlin fixed it: JetBrains replied that the fix would come in 2.1.21. The output would then have said "untested", as KGP does. The same holds today for an Xcode newer than 27.0. Naming a newer Kotlin helps only after the fact, and is one lookup in an official table. In its favour: KGP 2.1.21 still warns about Xcode 16.3, so KGP alone does not show that the upgrade helps.

### KMP-06: Several Kotlin frameworks in one app (key case)

1. **Failure:** two static debug Kotlin frameworks clash. [KT-42254](https://youtrack.jetbrains.com/issue/KT-42254), open. Also [koin#1933](https://github.com/InsertKoinIO/koin/issues/1933).
2. **Diagnosed today by:** following the link in the runtime message, or reading the two paths in the linker error.
3. **Native output:** two forms.
   - Link: "duplicate symbol '_ktypew:kotlin.Any' in:", followed by `First.framework` and `Second.framework` (issue). **It names both frameworks.**
   - Run: "runtime injected twice; https://youtrack.jetbrains.com/issue/KT-42254 might be related" (v2.4.21 and v2.5.0 source). It names no framework, but the linked issue gives the cause and three ways out: one combined framework, dynamic frameworks, or caches off. The last is out of date: KGP removed `kotlin.native.cacheKind` in 2.3.20 and offers a DSL instead (v2.5.0 source).
   - KGP v2.5.0 has no check. KMS catalogue lists `duplicate symbol` with the umbrella fix; KMS also says to link one Kotlin framework per app.
4. **BridgeCheck inspects (BC-KMP-002):** framework declarations and `isStatic` in build scripts; `project.pbxproj`, run scripts and `Podfile`.
5. **Proposed output:**
   ```
   WARNING BC-KMP-002  Target 'iosApp' links 2 static Kotlin frameworks: shared, shared-ui
     shared/build.gradle.kts:18     framework, isStatic = true
     shared-ui/build.gradle.kts:15  framework, isStatic = true
     iosApp.xcodeproj/project.pbxproj:210, :214
     Debug builds of this setup can fail (KT-42254).
     Next: export both modules from one framework.
   ```
6. **Type:** heuristic. It matches a risky pattern; it does not observe the failure.
7. **False positive:** release-only use (the issue says static release frameworks work); caches already off; frameworks in different targets. **False negative:** convention plugins, loops, generated Xcode projects, or a second framework delivered as a binary.
8. **Environment:** check on any of the three. Reproduction needs macOS: Apple silicon for Kotlin 2.5.0; Intel for 2.4.21 or older (expected, not tested).
9. **Fixture:** designed, not built (FX-03).

**Verdict: NO WIN.** The native message plus the page it links gives the cause and the fix, and the link error also names the frameworks. What is new is the list of modules and lines in the runtime form. This is the closest call in the gate: in koin#1933 one user needed three weeks despite the link, so the list has some value. The strict rule excludes it, and the failure is not reproduced on current Kotlin. Under the roadmap's literal wording, which compares only with the message, the runtime form would be a win.

### KMP-07: Missing `-lsqlite3` with a static framework (key case)

1. **Failure:** undefined SQLite symbols with SQLDelight. [sqldelight#5368](https://github.com/sqldelight/sqldelight/issues/5368)
   - **Correction:** the issue as opened is **not** the static case. It failed in Gradle, in `:core-di:linkDebugFrameworkIosArm64`; a collaborator assumed a dynamic framework, and the posted script sets no `isStatic` (default `false`). BC-KMP-001 would not apply to it.
   - The static case is in a [comment thread of 2024-09-02](https://github.com/sqldelight/sqldelight/issues/5368) in the same issue: SQLDelight 2.0.2, Kotlin 2.0.20, one module, static, fixed with `-lsqlite3` in Xcode. This gate scores that case.
2. **Diagnosed today by:** searching for the symbol names, or finding the `linkSqlite` note in the [SQLDelight docs](https://sqldelight.github.io/sqldelight/latest/multiplatform_sqlite/gradle/).
3. **Native output:** "Undefined symbols for architecture arm64" and a list from `_sqlite3_bind_blob` on (comment, Kotlin 2.0.20). It gives no setting, no fix and no link. SQLDelight 2.4.1 docs say of static frameworks: "this flag has no effect". The plugin code that adds the flag has no warning for static frameworks, and KGP v2.5.0 diagnostics mention neither SQLite nor `linkerOpts`. KMS catalogue has the symptom, both causes and the fix; its report does not check for it.
4. **BridgeCheck inspects (BC-KMP-001):** the native driver dependency, `isStatic = true`, and SQLite in the app target's linker flags, frameworks phase, `Podfile` and podspec.
5. **Proposed output:**
   ```
   WARNING BC-KMP-001  Static framework 'shared' uses SQLDelight, but target 'iosApp' does not link SQLite
     gradle/libs.versions.toml:14  app.cash.sqldelight:native-driver
     shared/build.gradle.kts:21    isStatic = true
     iosApp.xcodeproj/project.pbxproj:310  OTHER_LDFLAGS has no -lsqlite3
     linkSqlite has no effect on a static framework.
     Next: add -lsqlite3 to Other Linker Flags of 'iosApp'.
   ```
6. **Type:** deterministic matching of literals. Whether the link then fails is a prediction, hence `WARNING`.
7. **False positive:** SQLite linked by a Swift import, package, pod or SQLCipher. **False negative:** the dynamic multi-module case that opened the issue; `isStatic` in a convention plugin; flags set for only one configuration, unless each is checked.
8. **Environment:** check on any of the three. Reproduction needs macOS: Apple silicon for Kotlin 2.5.0; Intel for 2.4.21 or older (expected, not tested).
9. **Fixture:** designed, not built (FX-02).

**Verdict: WIN (projected).** The linker gives only symbols; the output gives the cause, three files and the exact setting. Unverified: the failure on Kotlin 2.4.21 or 2.5.0 with SQLDelight 2.4.1. Supporting signs: [KT-74836](https://youtrack.jetbrains.com/issue/KT-74836) is open, SQLiter's `.def` file has no iOS linker option, and a SQLDelight collaborator [wrote on 2025-08-20](https://github.com/sqldelight/sqldelight/pull/5828) that a static framework still needs the flag in Xcode and that the topic "comes up regularly".

### KMP-08: Linker options dropped from `.def` files

1. **Failure:** a static framework loses every option after the first that is not `-l` or `-framework`. [KT-85865](https://youtrack.jetbrains.com/issue/KT-85865), open.
2. **Diagnosed today by:** inspecting the framework's load commands, or finding the issue.
3. **Native output:** undefined symbols in the Xcode link. No exact text is in KT-85865; the duplicate [KT-91084](https://youtrack.jetbrains.com/issue/KT-91084) reports 152 undefined symbols in an SDL case. The compiler drops the options silently; the loop is still in v2.5.0 source, commented "Ignore the rest". KMS has only general undefined-symbol entries.
4. **BridgeCheck inspects:** nothing in the MVP. BC-KMP-004 is "Later" and would read `.def` files and `isStatic`.
5. **Proposed output:** none.
6. **Type:** a later rule would be deterministic for the dropped options.
7. **False positive:** none now; later, a library already linked in Xcode. **False negative:** every case; later, `.def` files inside published libraries.
8. **Environment:** a file check would run anywhere. Reproduction needs macOS: Apple silicon for Kotlin 2.5.0; Intel for 2.4.21 or older (expected, not tested).
9. **Fixture:** designed, not built (FX-10).

**Verdict: NO WIN.** No MVP rule. On paper BC-KMP-004 would meet criteria 1 and 3, because no tool found explains the drop. JetBrains rates the likelihood low.

### INT-03: SKIE does not support the Kotlin version

1. **Failure:** SKIE 0.10.1 stops the build on Kotlin 2.1.20. [SKIE#142](https://github.com/touchlab/SKIE/issues/142)
2. **Diagnosed today by:** the SKIE error.
3. **Native output:** "Error: SKIE 0.10.1 does not support Kotlin 2.1.20." (issue). It then lists every supported version and says what to do. KMS report checks the pair before a build.
4. **BridgeCheck inspects:** nothing. The rule was rejected.
5. **Proposed output:** none.
6. **Type:** would be deterministic with a maintained version map.
7. **False positive:** none now; an old map would flag supported pairs. **False negative:** every case.
8. **Environment:** a file check would run anywhere. Reproduction needs macOS (assumed; not tested).
9. **Fixture:** a text fixture is feasible, not built.

**Verdict: NO WIN.** No rule, and the native message is complete. Expected.

## 6. Score

| Case | MVP rule | Verdict | Grade | Type | Main reason |
|---|---|---|---|---|---|
| AND-01 | BC-AND-001 | **WIN** | Projected | Deterministic | Native message names no JDK, limit or fix |
| AND-06 | None (Later) | NO WIN | - | - | No MVP rule |
| AND-07 | None (Later) | NO WIN | - | - | No MVP rule |
| AND-08 | BC-AND-002, conditional | NO WIN | - | Deterministic | KGP 2.2.20+ gives file, cause and fix |
| IOS-01 | BC-IOS-001 | NO WIN | - | Deterministic | Reported file type is not read |
| IOS-04 | BC-IOS-004 | **WIN** | **Confirmed** | Deterministic | Native advice is wrong; real error is linked |
| IOS-05 | BC-IOS-004 | NO WIN | - | Deterministic | Cause unknown |
| IOS-06 | BC-IOS-002 | **WIN** | Projected | Deterministic | Build is silent; crash only on a device |
| IOS-08 | BC-IOS-002 | NO WIN | - | Deterministic | dyld names the library at first launch |
| IOS-10 | None (Later) | NO WIN | - | - | No MVP rule |
| KMP-01 | None (rejected) | NO WIN | - | - | KGP gives the fix |
| KMP-02 | None (deferred) | NO WIN | - | - | KGP 2.4.0+ gives the fix |
| KMP-03 | None (Later) | NO WIN | - | - | No MVP rule |
| KMP-04 | BC-KMP-003 | NO WIN | - | Deterministic | No fixed Kotlin existed to recommend |
| KMP-06 | BC-KMP-002 | NO WIN | - | Heuristic | Linked issue gives cause and fix |
| KMP-07 | BC-KMP-001 | **WIN** | Projected | Deterministic | Linker gives symbols only |
| KMP-08 | None (Later) | NO WIN | - | - | No MVP rule |
| INT-03 | None (rejected) | NO WIN | - | - | SKIE gives the full message |

| Test | Needed | All wins | Confirmed wins only |
|---|---|---|---|
| Number of wins | 6 | **4: fails** | **1: fails** |
| Different MVP rules | 3 | 4: passes | 1: fails |
| Includes BC-KMP-001, BC-KMP-002 or BC-IOS-002 | Yes | Yes: passes | No: fails |
| Owner's condition: KMP-06 and KMP-07 both win | Yes | KMP-07 only: **fails** | Neither: fails |

Six Gradle–Xcode cases (KMP-01, KMP-02, KMP-04, KMP-06, KMP-07, KMP-08): **1 win, projected.**

**How much depends on judgement:**

- Eight of the 18 cases have no MVP or conditional rule, so at most ten could win.
- The closest refusals are KMP-06, then KMP-04. Changing only KMP-06 gives 5 wins, still a no-go. Changing both gives 6, which would pass the roadmap's count and the owner's KMP condition, but only on projected wins.
- The weakest wins are IOS-06, whose value is mainly timing, and AND-01, whose reported pair reportedly works on Gradle 8.14.4. Losing either lowers the score further.
- **The result depends on how the roadmap is read.** The table shows the other readings. None was chosen, because the owner asked for a strict comparison that includes available diagnostic information, and because a "go" would start the MVP, not the later rules.

  | Reading | Added wins | Total | Roadmap rule | Owner's KMP condition |
  |---|---|---|---|---|
  | Used here | - | 4 | Fails | Fails |
  | Ignore the page a message links to | KMP-06 | 5 | Fails | Passes |
  | Count "Later" rules | KMP-08, AND-07 | 6 | Passes | Fails |
  | Literal: any cause, file or action absent from the message, on today's versions | KMP-06, KMP-04, IOS-08 | At least 7 | Passes | Passes |

- No reading gives more than one confirmed win today.
- IOS-04 needs `--log` and IOS-06 needs `--app`. A plain `bridgecheck scan` would give only AND-01 and KMP-07.

## 7. Decision and consequences

**Verdict: NO-GO.** No production code, no `v0.1.0-cli-foundation`, and no milestone tag on the strength of this gate.

The roadmap's action for a no-go is to offer the best rules elsewhere. Candidates, for the owner to decide; nothing has been posted:

| Finding | Possible home |
|---|---|
| KMP-07: warn when `linkSqlite` is on and a framework is static | SQLDelight Gradle plugin, which already visits every native binary |
| KMP-08: warn when `.def` options are dropped | Kotlin/Native, on KT-85865 |
| KMP-06: name the frameworks, or warn about several static ones | KGP, on KT-42254 |
| IOS-04: triage entry for the misleading message | kmp-mobile-skills, which has none |
| AND-01: compare the wrapper's Gradle with the JDK | `toolchain_report.py`, which reads both |

If the owner overturns the decision, the roadmap also removes MVP rules with no win: BC-KMP-002, BC-KMP-003, BC-IOS-001 and BC-IOS-003 (no case in the 18 tests BC-IOS-003). BC-AND-002 does not enter.

**What could change the result:** building FX-02 and FX-03 on current Kotlin (KMP-D1). That could confirm or withdraw KMP-07. It cannot turn KMP-06 into a win by itself, because that refusal rests on the native message, not on reproduction. It needs the owner's approval, since the stop applies.

## 8. Corrections to earlier documents

Found while checking. The review in section 9 verified each one; the last column of its table shows what was applied.

- **KMP-07:** the catalog's main source, #5368, opened with a Gradle link that is probably dynamic. The static evidence is in its comments, from 2024-09-02. A [later comment of 2024-11-04](https://github.com/sqldelight/sqldelight/issues/5368) reports the same Xcode fix, so "the newest report is from July 2024" is not exact. That comment does not say whether the framework was static.
- **KMP-06:** the roadmap's "the message does not name the frameworks" is true only for the runtime form. The linker form names both.
- **KMP-06, workaround:** `kotlin.native.cacheKind=none` no longer works from Kotlin 2.3.20; KGP v2.5.0 reports the property as removed.
- **BC-IOS-002, remediation:** the advice to add a package "with only a binary target" directly to the app is not supported. The issue says Xcode does not offer such a package for embedding. The comment where this helped used lottie-spm 4.2.0, which already has a [stub source target](https://github.com/airbnb/lottie-spm/blob/4.2.0/Package.swift).
- **AND-07:** "no clear tool found" should mention KGP's `DeprecatedKotlinVersionKotlinDsl`, from 2.3.0, which covers a neighbouring case.
- **IOS-01:** the reported binary was a plain `.framework`, which BC-IOS-001 does not read.
- **Open question in the architecture:** KGP parses only major and minor Xcode numbers. So 26.0.1 equals 26.0, and 26.1 is above 26.0 and triggers the warning.
- **KMP-04:** KGP's own limit can differ from the published table. At v2.1.21 the source says 16.0; the table says 16.3. At v2.2.21 the source still says 16.0; the table says 26.0.

## 9. Independent review

Done 2026-12-24 by a reviewer who did not write sections 1 to 8. The aim was to prove the verdicts wrong in both directions. Reading only: nothing was built, and nothing was checked on Apple silicon.

**Checked against primary sources**

- The issues and comments behind the four wins, the close refusals, AND-06 and AND-08. KMP-01, KMP-02, KMP-03, KMP-08 and INT-03 were checked in part, mainly the native messages.
- KGP diagnostics at nine versions from v2.1.0 to v2.5.0; the Xcode version limits; the Kotlin/Native runtime message and linker-option code.
- Swift 6.4.4: message, builder and test. Gradle: startup check and Java matrix. SQLDelight 2.4.1: docs and plugin. SQLiter's `.def` file.
- The claims about KMS, by reading or searching its files.

**Wins, attacked:** no native check was found that already gives the same information. AND-01, IOS-06 and KMP-07 stay projected. IOS-04 stays confirmed for the message class, not for Lottie itself. IOS-06 is the weakest: without credit for early detection it falls, and the total is 3.

**Refusals, attacked:** KMP-06 is a fair refusal only under the strict reading. KMP-04, IOS-05 and IOS-08 stand for the cases as reported. AND-07 and IOS-10 are refused because no MVP rule covers them; AND-07 is a real gap, IOS-10 is not.

**Bias:** the count is right: eight cases have no MVP or conditional rule, so six wins were needed from ten cases. This works against BridgeCheck. So does the choice of cases: IOS-02, IOS-03 and IOS-07, which MVP rules cover, are not in the list, and BC-IOS-003 has no case. In the other direction, the project chose both the cases and the rules, and KMP-07 is scored on a comment, not on the issue as opened. The list was fixed in advance, so it was not changed.

| Correction in section 8 | Verified | Applied to |
|---|---|---|
| KMP-07 source and dates | Yes | Both catalogs |
| KMP-06 linker form | Yes | Not applied: the error is in the roadmap; the catalogs speak only of the runtime message |
| KMP-06 workaround (added by the review) | Yes | Both catalogs |
| BC-IOS-002 remediation (added by the review) | Yes | Diagnostics catalog |
| AND-07 neighbouring check | Yes | Not applied: an omission, not an error |
| IOS-01 file type | Yes | Diagnostics catalog |
| Xcode patch versions | Yes | Not applied: an open question in the architecture |
| KMP-04 limit and table differ | Yes | Not applied: no statement in the catalogs is wrong |

**Changed in this document:** no verdict. Corrected: the IOS-04 sample path, the IOS-06 native text and advice, and the KMP-06 workaround. Added: the table of readings in section 6 and evidence for AND-01, KMP-04 and KMP-07.

**Final scores:** roadmap rule, 4 of 18, fails. Confirmed wins only, 1 of 18, fails. **NO-GO stands under the strict reading the owner asked for.** It is not robust to a looser one, so the owner should confirm the reading.

## 10. Limits

- No build was run and no tool was installed. Three of four wins are arguments on paper.
- The cases were chosen by this project, so the score does not measure demand.
- IDE assistants were not compared; their answers are not repeatable.
- **No KMP developer outside the project has reviewed the scores.** The roadmap asks for one if available.
- Swift, Kotlin, SQLDelight and KMS were read at the versions named above. Later releases may differ.

## 11. Reproduction experiment

Done 2026-12-24, after the gate. Intel Mac only: Kotlin 2.4.21, Gradle 8.14.9, JDK 17, SQLDelight 2.4.1, Xcode 26.1, iOS 18.3 simulator, `iosX64`. Commands, fixtures and output are in [reproductions/kmp-06-07](reproductions/kmp-06-07/README.md). **Nothing here validates Apple silicon, a device or Kotlin 2.5.0.**

### KMP-07: confirmed reproduction

- **Observed:** the app link fails in Debug and Release with 30 undefined `_sqlite3_*` symbols. `-lsqlite3`, a dynamic framework, or `import SQLite3` in Swift each make it build and run.
- **Scope:** this is the static case from the issue's comments, not the Gradle link that opened the issue.
- **What Gradle and Xcode report:** "Undefined symbols for architecture x86_64", then lines such as `_co_touchlab_sqliter_..._wrapper68 in Shared[4](libco.touchlab:sqliter-driver-cinterop-sqlite3-cache.a.o)`. No warning about SQLite, `linkSqlite` or static linking, and no setting or fix.
- **What BridgeCheck would add:** that `isStatic` is why `linkSqlite` has no effect, the file and line, and the `-lsqlite3` action.
- **Correction:** the gate said the linker gives only symbols. It also names the `Shared` framework and the SQLiter SQLite library, so a developer learns which library needs SQLite. The added value is the cause and the setting.
- **False positive, now shown:** with `import SQLite3` and no flag, the app works. A rule that only reads linker settings would warn wrongly. The catalog already requires `NOT_DETERMINABLE` for this.

### KMP-06: partial reproduction

- **Observed:** with two static frameworks in Debug, the build **succeeds** with 40 duplicate-symbol warnings, and the app fails at launch with `runtime injected twice`. The link **error** reported in KT-42254 did not occur.
- **What Xcode and the runtime report:** each warning names both `First.framework` and `Second.framework` with their module folders. One duplicated symbol is literally `_See https://youtrack.jetbrains.com/issue/KT-42254`. The runtime message gives the same link.
- **What BridgeCheck would add:** script and project line numbers, a notice before the build, and the combined-framework advice. Its one real advantage is that warnings inside a successful build are easy to miss.
- **Corrections:** the gate's proposed text says Debug builds "can fail"; here the build passed and the launch failed. The names of the frameworks are in the build log even for the runtime form.
- **Remedies tested:** a static Release build, dynamic frameworks, one combined framework, and disabling the cache for Kotlin 2.4.21 all run. The shared-type limitation was not tested.

### What this changes

| Question | Answer |
|---|---|
| Do both failures occur on this toolchain? | KMP-07 yes. KMP-06 yes at launch, not as a link error |
| Does reproduction show added diagnostic value? | No. It tests the failures; BridgeCheck does not exist |
| KMP-07 grade | Left **projected**: the grade requires current versions, and Kotlin 2.5.0 is untested. Counting 2.4.21 as current would give 2 confirmed wins of 18 |
| KMP-06 verdict | Stays **NO WIN**, and the build log strengthens the refusal |
| Score and verdict | **4 of 18, NO-GO, unchanged** |
