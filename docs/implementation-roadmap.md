# Implementation roadmap

Status: **on hold.** The validation gate (VAL-01) returned **NO-GO** on 2026-12-24: 4 wins of 18 (6 needed), 1 of them confirmed. See [the validation gate](research/validation-gate.md). The plan below is kept for reference and does not start unless the owner overturns the result.

Related: [diagnostics catalog](diagnostics-catalog.md), [architecture](architecture.md), [evidence catalog](research/evidence-catalog.md), [competitor analysis](research/competitor-analysis.md).

## 1. Recommended focus

**Recommendation: build the MVP for KMP teams that ship to iOS.** Android-only and iOS-only developers remain in the product's audience, but they do not drive the MVP. The owner can overturn this.

Reasons:

- The clearest gaps are at the Gradle to Xcode boundary (KMP-06, KMP-07) and in built Apple artifacts (IOS-06, IOS-07, IOS-08).
- Android toolchain problems are real, but KGP, AGP, Android Studio and official agent skills already explain most of them.
- The competitor analysis found a real but narrow gap, and weak demand signals for separate doctor tools.

Five of the eight MVP rules still help teams without KMP: BC-IOS-001 to BC-IOS-004 for any iOS app, and BC-AND-001 for any Gradle project.

## 2. MVP

| Priority | Diagnostic | Why it is in | Main doubt |
|---|---|---|---|
| 1 | BC-KMP-001 SQLite linker flag | Reported from 2019 to 2024, documented, spans Gradle and Xcode, no check found | Not reproduced on current Kotlin |
| 2 | BC-IOS-002 missing embedded library | The build passes and the app crashes; no check found | Needs a built app |
| 3 | BC-KMP-002 several Kotlin frameworks | Open since 2020; the runtime message does not name the frameworks (the link error does) | Convention plugins may hide them |
| 4 | BC-IOS-004 misleading Swift error | The message still misleads in Swift 6.2.1; experiment done | Sometimes no real cause is in the log |
| 5 | BC-IOS-001 XCFramework slices | Still reported in 2026; experiment done | Xcode reports it at build time |
| 6 | BC-AND-001 JDK and Gradle | Gradle plugins cannot run at this point | IDEs may use another JDK |
| 7 | BC-KMP-003 toolchain range | Its data is needed by other rules | High overlap; data ages |
| 8 | BC-IOS-003 static archive embedded | Almost free with BC-IOS-002 | Evidence is mostly from Xcode 12 |

BC-AND-002 (AGP 9) did not win in the gate, so it does not enter the MVP.

The MVP also includes text and JSON output, `--fail-on` for CI, and a redacted report. It does not include automatic fixes, running builds, an IDE plugin, network access or AI features.

## 3. Validation gate

The largest risk is not technical. Developers may not need a separate tool, because KGP, Xcode, IDE assistants and free skills already help. The gate tests this **before** production code is written.

### VAL-01: message comparison

For each of 18 cases, write down the native message and the exact output BridgeCheck would give. The cases, fixed in advance:

AND-01, AND-06, AND-07, AND-08, IOS-01, IOS-04, IOS-05, IOS-06, IOS-08, IOS-10, KMP-01, KMP-02, KMP-03, KMP-04, KMP-06, KMP-07, KMP-08, INT-03.

The list includes cases BridgeCheck is expected to lose, such as KMP-01 and INT-03.

Use the message quoted in the issue or in KGP source. Where possible, also compare the output of `toolchain_report.py`. The proposed output may use only facts that the documented detection method can really obtain.

A case is a **win** only if all three are true:

1. The output gives a cause, file or next action that the native message does not.
2. The evidence catalog supports it.
3. It needs no fact that the detection method cannot obtain.

| Result | Decision |
|---|---|
| **Go:** at least 6 of 18 wins, from at least 3 MVP rules, including BC-KMP-001, BC-KMP-002 or BC-IOS-002 | Start the CLI foundation |
| **No-go:** anything less | Stop. Offer the best rules to KGP, SKIE documentation or existing skills. The owner may overturn this |

An MVP rule with no win is removed from the MVP even if the overall result is "go".

Limits: one third is a judgement taken from the competitor analysis, not a measured threshold. The cases were chosen by this project, so the score is not a measure of demand. At least one KMP developer outside the project should review the scores if one is available. If not, record that.

### VAL-02: parser and false-positive check

Run after the KMP diagnostics milestone, on at least five public KMP projects. For each rule, record whether it reached an answer and whether the answer was right.

- If BC-KMP-001 or BC-KMP-002 reaches no answer in more than half of the projects where it applies, redesign the input (for example, a build log or a user-supplied export) before continuing.
- Any wrong `FAILURE` or `UNSUPPORTED` result blocks the release.

Downloading these projects needs the owner's approval.

**Result (2026-12-24): NO-GO.** [Full comparison and independent review](research/validation-gate.md). KMP-07 is a projected win and KMP-06 is not a win. A looser reading of this rule would pass it; the gate document shows each reading, and the strict one applies.

## 4. Milestones

**Recommended order: KMP before iOS, and Android last.** The tag names stay the same. The KMP rules carry the most value and the largest technical risk, which is reading Gradle files without running Gradle. That should be tested first.

| Order | Tag | Content | Entry condition |
|---|---|---|---|
| 0 | `v0.1.0-stage0-research` | The six documents | - |
| 1 | `v0.1.0-cli-foundation` | `core`, `cli`, parsers, report | VAL-01 is "go" |
| 2 | `v0.1.0-kmp-diagnostics` | BC-KMP-001 to BC-KMP-003, then VAL-02 | Foundation done |
| 3 | `v0.1.0-ios-diagnostics` | BC-IOS-001 to BC-IOS-004 | VAL-02 passed |
| 4 | `v0.1.0-android-diagnostics` | BC-AND-001, and BC-AND-002 if approved | Foundation done |
| 5 | `v0.1.0-mvp` | Packaging, documentation, full test run | All above |

If the owner prefers the original order (Android, iOS, KMP), nothing breaks. VAL-02 would then happen later and leave more work at risk.

These tags are annotated and go on `develop`. They look like SemVer pre-releases but sort alphabetically, so `v0.1.0-stage0-research` sorts *after* `v0.1.0-mvp`. Release automation must not choose "the latest version" from them.

## 5. Tasks

### Gate

| ID | Task | Done when |
|---|---|---|
| VAL-01 | Message comparison for 18 cases | `docs/research/validation-gate.md` has every case, score and the decision |

### CLI foundation

| ID | Task | Done when |
|---|---|---|
| FND-01 | Gradle build with `core` and `cli`; choose libraries and versions | It builds and tests on Linux and macOS; licences are recorded |
| FND-02 | Facts, results, rule interface, engine | A sample rule returns all five statuses; a rule that throws does not stop the others |
| FND-03 | Text and JSON reports, exit codes, redaction | Expected-output tests pass; two runs give identical bytes |
| FND-04 | Wrapper, properties and version catalog readers | Aliases and missing keys are tested; unknown values carry a reason |
| FND-05 | Gradle script reader | Every row of the table in architecture section 6 has a test |
| FND-06 | Xcode project and `.xcconfig` reader | Output matches `plutil` for all fixtures on macOS |
| FND-07 | Command runner with an allowed list | Only listed commands can run; `--no-exec` and time limits are tested |
| FND-08 | Compatibility data and lookup | Each row has a source and date; "newer than the data" is tested |
| FND-09 | CI and the read-only test | A deliberate write in a test makes CI fail |

### KMP diagnostics

| ID | Task | Done when |
|---|---|---|
| KMP-D1 | Build FX-02 and FX-03 for real | Both native errors are recorded with exact versions, or the rule is withdrawn |
| KMP-D2 | BC-KMP-001 | Four fixture types pass; the `import SQLite3` case is not a warning |
| KMP-D3 | BC-KMP-002 | Frameworks used by different targets do not trigger it |
| KMP-D4 | BC-KMP-003 | Above maximum is `WARNING`; Xcode versions compare by major and minor, as in KGP |
| VAL-02 | Parser and false-positive check | Results are recorded and the criteria in section 3 are met |

### iOS diagnostics

| ID | Task | Done when |
|---|---|---|
| IOS-D1 | Script that builds FX-04, FX-05 and FX-06 | It runs on Intel and Apple silicon Macs |
| IOS-D2 | BC-IOS-001 | A mislabelled slice is `FAILURE`; a device-only SDK is `WARNING` |
| IOS-D3 | BC-IOS-002 and BC-IOS-003 | Weak, system and Swift runtime libraries and extensions do not trigger it |
| IOS-D4 | BC-IOS-004 | A log without a real cause gives "underlying error not found" |

### Android diagnostics

| ID | Task | Done when |
|---|---|---|
| AND-D1 | BC-AND-001 | Each JDK source is tested in order; toolchain settings do not trigger it |
| AND-D2 | BC-AND-002, only if approved | Opt-out flags are respected; the failing KSP pairs are tested |

### MVP

| ID | Task | Done when |
|---|---|---|
| MVP-01 | Packaging: a zip with start scripts and a checksum | It runs on a clean macOS and Linux machine with Java 17 |
| MVP-02 | User documentation, with one page per diagnostic ID | Each result links to its page |
| MVP-03 | Release check | Every MVP rule meets the testing rule in architecture section 13; the data is less than 30 days old |

## 6. Fixture scenarios

Only the experiments in the evidence catalog (EXP-1 to EXP-5) and the Xcode command test in the architecture (ARCH-EXP-1) have been run, plus the [FX-02 and FX-03 reproduction](research/reproductions/kmp-06-07/README.md) on an Intel Mac with Kotlin 2.4.21. **No Android build and no Kotlin 2.5.0 build has been run.**

| ID | Scenario | How to build it | Expected native symptom | Executed? |
|---|---|---|---|---|
| FX-01 | Gradle 8.14.3 on JDK 25 | Empty project with a wrapper. No Android SDK | `Unsupported class file major version 69` | No |
| FX-02 | SQLDelight in a static framework | One KMP module with the native driver and `isStatic = true`; an app without `-lsqlite3` | Undefined `_sqlite3_*` symbols | **Yes**, Intel, 2.4.21 |
| FX-03 | Two static Kotlin frameworks | Two KMP modules, both `isStatic = true`, linked in one app; debug build | Duplicate symbol, or `runtime injected twice` | **Yes**, Intel, 2.4.21: warnings, then the runtime form |
| FX-04 | Wrong XCFramework slice | Compile a C file for device and simulator with `clang`, build an XCFramework, then put the device library in the simulator slice | `building for 'iOS-simulator', but linking in object file ... built for 'iOS'` | **Yes**, EXP-1 |
| FX-05 | App with a missing framework | Link a small binary to `@rpath/Foo.framework/Foo`, put it in an `.app` folder and leave out the framework | `Library not loaded` | Partly: EXP-4 read the load commands. No `.app` was made |
| FX-06 | Static archive embedded | Put a static `Foo.framework` in `App.app/Frameworks` | Upload error; cannot be tested locally | Partly: EXP-4 separated static from dynamic |
| FX-07 | Misleading Swift error | Build a module with library evolution, then add an invalid declaration to its `.swiftinterface` | `this SDK is not supported by the compiler`, after the real error | **Yes**, EXP-2, as a synthetic edit |
| FX-08 | Versions outside the table | Text files only: below minimum, inside, above maximum, newer than the data | None; this tests the lookup | No |
| FX-09 | AGP 9 with `kotlin-android` | Library module with AGP 9.x. Needs the Android SDK | `Cannot add extension with name 'kotlin'`, or KGP's newer message | No |
| FX-10 | Dropped `.def` options | `linkerOpts = -L/foo -lbar` with a static framework | Undefined symbols from `bar` | No |

FX-01 to FX-08 cover all eight MVP rules.

**Validation environments.** There are two, and results from one do not count for the other.

| Environment | Machine | Known state | Use for |
|---|---|---|---|
| Intel macOS | Office Mac (i9) | Xcode 26.1, JDK 23; no system Gradle or `kotlinc`; Android SDK platforms 34 to 37.1. All experiments so far ran here | Text rules, Apple artifact fixtures, KMP builds on Kotlin 2.4.21 or earlier (expected, not tested) |
| Apple Silicon macOS | Personal MacBook (M1 Max) | Not yet inspected; installed tools unknown. Nothing has been run on it | KMP builds on Kotlin 2.5.0, arm64 simulator behaviour |

- Kotlin 2.5.0 does not support Intel Mac hosts for Kotlin/Native (KMP-03), so FX-02, FX-03 and FX-10 on 2.5.0 need the M1 Max or an Apple silicon CI runner.
- A check that passes on one environment is recorded with that environment's name.
- FX-01 needs JDK 25, which is not the default JDK on the Intel Mac.

## 7. Testing and CI

The test levels are described in architecture section 13.

| Job | Runs on | When |
|---|---|---|
| Build, unit and text fixture tests | Linux | Every push and pull request |
| Same tests, for paths and line endings | Windows | Every pull request |
| Same tests, plus Apple fixtures and `plutil` comparison | macOS, Apple silicon | Every pull request |
| Real KMP builds, on Kotlin 2.4.21 and 2.5.0 | macOS, Apple silicon | Weekly and before a release |
| Real Android build, if BC-AND-002 is approved | Linux | Weekly and before a release |
| Age of compatibility data | Linux | Weekly; reports data older than 60 days |

CI has read-only repository permissions, pins actions to a commit, and uses no secrets for tests. The Xcode version is fixed and recorded, because runner images change.

## 8. Release strategy

- Work happens on `develop`. `main` is not pushed without the owner's explicit approval.
- Milestone tags are not public releases.
- The first public release is `v0.1.0`, after `v0.1.0-mvp` and the owner's approval. It is a zip file with a checksum on GitHub Releases.
- A Homebrew formula comes only after real use. Maven Central is not needed for a CLI.
- After 0.1.0, compatibility data gets its own patch releases.
- If the data cannot be kept current, remove BC-KMP-003. Wrong answers are worse than no answer.

## 9. Risks and dependencies

| Risk | Effect | Response |
|---|---|---|
| Few people need a separate tool | The project has no users | VAL-01 before any code |
| KGP adds the same check | A rule becomes redundant | Compare with KGP source at each release; retire the rule |
| Convention plugins hide values | Many `NOT_DETERMINABLE` results | VAL-02 with a stop condition |
| KMP-07 no longer happens on current Kotlin | The first rule loses its value | KMP-D1 before KMP-D2 |
| Compatibility data ages | Confident wrong answers | Dates in every result; age check in CI |
| `otool` output changes | Wrong or missing facts | Accept only known lines; keep recorded output |
| Users do not supply a built app or log | The strongest iOS rules never run | Explain in the summary which input would enable which rule |
| Tool name is not distinctive | Hard to find; possible conflict | Owner decision before 0.1.0 |

External dependencies: Apple's command-line tools, official compatibility pages, macOS CI runners, and Gradle and Kotlin downloads for real builds.

## 10. Unresolved decisions

| Decision | Who or what resolves it |
|---|---|
| Accept the NO-GO, or overturn it | Owner |
| Whether KMP-07 and KMP-06 still fail on Kotlin 2.4.21 and 2.5.0 | KMP-D1 |
| Whether IOS-06 still occurs with Xcode 26 | IOS-D1, or a real project |
| KMP-first focus and milestone order | Owner |
| Licence and product name | Owner, before 0.1.0 |

## 11. Next task

**Owner decision on the NO-GO.** VAL-01 is complete. Options are listed in [progress](progress.md#next-task). No implementation task is open.
