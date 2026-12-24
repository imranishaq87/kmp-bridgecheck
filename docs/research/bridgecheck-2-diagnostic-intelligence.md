# BridgeCheck 2.0: diagnostic intelligence research

Checked 2026-12-24. Research only: no product code exists. The Stage 0 findings and the [VAL-01 NO-GO](validation-gate.md) are the baseline and are not changed here.

The [acceptance criteria](#7-revised-acceptance-criteria-fixed-in-advance) were committed (`27a146f`) before any new research or experiment.

## 1. Executive summary

**Recommendation: NO-GO. Do not build a diagnostic intelligence layer, and do not reopen the focused CLI.**

- Five new failures were reproduced with real Xcode builds and simulator launches, chosen as the ones a coding agent was most likely to get wrong.
- A mid-sized general coding agent (Claude Sonnet class), reading only text files and logs, gave a fix that built and launched in **5 of 5**.
- Its explanation of the cause was fully right in 4 of 5. In the fifth its fix worked, but it missed why the fault happened.
- The gate needed the agent to fail in at least 3 of 5. It failed in 0, or 1 counted strictly.
- The collect, explain, fix and verify loop already ships in general tools. No evidence was found that developers want a separate cross-tool correlator.

What this does **not** show: that agents diagnose large real projects this well, or that a preventive check run before any symptom is worthless. Neither was tested.

## 2. Ecosystem and competitors

This adds to the [earlier competitor analysis](competitor-analysis.md). "Sourced" facts come from the linked page or from local tool output. No product below was run against these failures, except the general agent in section 5.

### Diagnostic inputs that a tool could collect

| Source | What it carries | Limit |
|---|---|---|
| [Gradle Problems API](https://docs.gradle.org/current/userguide/reporting_problems.html) | ID, details, solutions, location, severity | Marked incubating; needs a Gradle run |
| [Gradle Tooling API](https://docs.gradle.org/current/userguide/tooling_api.html) | Problem events, models, task progress | Uses the daemon and configures the build |
| [Kotlin Gradle plugin](https://github.com/JetBrains/kotlin/blob/v2.5.0/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/plugin/diagnostics/ProblemsReporter.kt) | Sends its diagnostics and compiler messages to the Problems API | Internal implementation |
| [Kotlin plugin inside Xcode](https://github.com/JetBrains/kotlin/blob/v2.5.0/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/plugin/mpp/apple/XcodeMessageReporting.kt) | Forwards the first line of the deepest cause as an Xcode `error:` | Solutions and links stay on the Gradle side |
| `xcrun xcresulttool get build-results` (Xcode 26.1) | Versioned JSON list of build issues | Needs a build with `-resultBundlePath` |
| [XCLogParser](https://github.com/MobileNativeFoundation/XCLogParser) | Steps, warnings and errors from `.xcactivitylog` | Log format has no public specification that was found |
| [Crash reports](https://developer.apple.com/documentation/xcode/interpreting-the-json-format-of-a-crash-report) | Exception, threads, loaded images | May contain private data |
| Built products (`nm`, `otool`, klib manifests) | Symbols, linkage, recorded linker options | Needs existing build output |

No shared key links a Gradle problem to an Xcode issue. Joining them would rest on target, architecture, path or message text. Whether Gradle-side problems appear as separate issues in an Xcode result bundle was not tested.

### Who already runs the collect, explain, fix, verify loop

| Product | What is documented | Not documented on the page read |
|---|---|---|
| [Gemini Agent Mode in Android Studio](https://developer.android.com/studio/gemini/agent-mode) | Reads build output, applies a fix, rebuilds and iterates | Kotlin Multiplatform for iOS, Xcode |
| [Xcode agents and MCP access](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode) | External agents use Xcode's project, build and test capabilities | Gradle beyond script-phase output |
| [MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP) | Build, run, simulator logs, debugger, structured results | Kotlin or Gradle |
| [gradle-mcp](https://github.com/rnett/gradle-mcp) | Runs builds and indexes Problems API failures for agents | Xcode |
| [Develocity MCP servers](https://docs.develocity.ai/2026.2/integrations/agentic-ai/mcp-servers/) | Failures, stack traces, build comparison (commercial) | Xcode |
| [Bitrise AI Build Fixer](https://docs.bitrise.io/en/bitrise-ci/run-and-analyze-builds/build-data-and-troubleshooting/ai-build-fixer) | Summarises a failed CI build and pushes a fix for review | Kotlin Multiplatform |
| [kmp-mobile-skills triage](https://github.com/Kushpawan/kmp-mobile-skills/blob/main/skills/kmp-build-failure-triage/SKILL.md) | The same workflow for KMP, written for agents, with the SQLite and duplicate-framework cases | No deterministic checks across build outputs |
| [KMP-NativeCoroutines](https://github.com/rickclephas/KMP-NativeCoroutines), [SKIE](https://skie.touchlab.co/) | Change how Kotlin appears in Swift, preventing some interop faults | They are not diagnosers |

A shell-capable agent can already run Gradle, `xcodebuild`, `nm`, `otool` and `simctl` itself. CocoaPods and Swift Package Manager keep resolved versions in `Podfile.lock` and `Package.resolved`, which any tool can read.

**Not found:** a tool that deterministically joins Gradle problems, Xcode issues and facts from built binaries under stable rule IDs. The search was not exhaustive, and no demand for it was found.

## 3. Diagnostic gaps

The strongest pattern was not scattered logs. It was **a cause inside an artifact nobody opens**: a klib manifest, a symbol table, a stale binary. That points to a binary inspector, which is much narrower than a diagnostic intelligence layer.

| Area | Finding |
|---|---|
| Gradle to Xcode | `PhaseScriptExecution` confuses people, but the real error is in the full log. No new tool is needed |
| Linking and missing symbols | Real gaps where a published library carries the cause |
| Static and dynamic frameworks | Already covered by KMP-07 and IOS-06; widely documented |
| Duplicates | Real, sometimes silent: two copies of a native library |
| Swift and Kotlin interop, concurrency | **No confirmed tool gap.** Exceptions crossing into Swift are named at run time. The main-thread `suspend` limit is off by default in Kotlin 2.4.21 |
| Toolchain and dependency versions | Real; partly covered by Kotlin plugin warnings; needs a version table that goes stale |
| Architecture | Covered in part by plugin warnings (KMP-02, KMP-03) |
| Build succeeds, launch fails | The most promising group: cases 1, 2, 4 and 5 below |
| CI-only and environment | Missing JDK or sandboxed daemon; messages are mostly clear |

Several gaps are upstream bugs or publisher mistakes, so their useful life is short.

## 4. Opportunity matrix

**Status:** *R* = reproduced here (or in the earlier experiment); *P* = primary report or documentation, not reproduced; *U* = no usable report. **Effort:** L, M, H. **Benefit** is judgement, not measurement.

| # | Scenario, severity | Tools involved | What they already reveal | What BridgeCheck could add | Status, evidence | Confidence | Effort | Realistic benefit |
|---|---|---|---|---|---|---|---|---|
| W01 | Linker options in a library silently dropped (High) | klib, Xcode `ld` | Missing symbol names | Name the dropped flag and library | R (case 3), [KT-85865](https://youtrack.jetbrains.com/issue/KT-85865) | High | M | Low: rare, and an agent fixed it |
| W02 | Library carries its publisher's Xcode path (High) | klib, `ld`, Xcode | Undefined symbol and a "search path not found" warning | Attribute the path to the dependency | P, [purchases-kmp#1067](https://github.com/RevenueCat/purchases-kmp/issues/1067) | High | L | Low: the warning is a strong hint |
| W03 | Library expects another native SDK version (High) | Gradle, SwiftPM or CocoaPods, `ld`, dyld | Missing class name | Compare both resolved versions and symbols | P, [sentry-kotlin-multiplatform#587](https://github.com/getsentry/sentry-kotlin-multiplatform/issues/587) | Medium | H | Medium |
| W04 | Static framework with SQLDelight needs `-lsqlite3` (High) | Gradle, Xcode `ld` | 30 `_sqlite3_` symbols | Explain that `linkSqlite` has no effect | R, KMP-07 | High | L | Low: widely documented |
| W05 | App links, Kotlin tests do not (Medium) | Gradle, SwiftPM | Task and framework name | Say only the test binary lacks it | P, [sentry-kotlin-multiplatform#176](https://github.com/getsentry/sentry-kotlin-multiplatform/issues/176) | High | M | Medium |
| W06 | Native library linked twice (High) | Gradle cinterop, Xcode, runtime | Nothing for plain C state | Show two images define the same symbol | R (case 1), [purchases-kmp#882](https://github.com/RevenueCat/purchases-kmp/issues/882) | High | M | Low: an agent solved it |
| W07 | Several Kotlin frameworks (High) | Xcode, runtime | Warnings and the crash name the issue | Join warning to crash | R, KMP-06 | High | L | Low |
| W08 | Framework embedded in an app extension (Medium) | Xcode, App Store validation | Path of the nested bundle | Name the script phase | P, [KT-67271](https://youtrack.jetbrains.com/issue/KT-67271) | Medium | L | Low |
| W09 | Hard link to a class newer than the OS (Critical) | Kotlin, `ld`, dyld | Class name, at launch only | Find it before launch, name the library | R (case 2), [KT-70083](https://youtrack.jetbrains.com/issue/KT-70083) | High | M | Medium: preventive value untested |
| W10 | Incompatible library versions (High) | Gradle, Kotlin runtime | Missing symbol at run time; silent build | Name the dependency that forced the upgrade | R (case 4), [kotlinx-datetime#568](https://github.com/Kotlin/kotlinx-datetime/issues/568) | High | M | Low: the compiler already has a setting that reports it |
| W11 | Compose resources missing in a framework module (High) | Gradle, runtime | Expected resource path | Say no copy task ran | P, [KT-66790](https://youtrack.jetbrains.com/issue/KT-66790) | Medium | M | Medium |
| W12 | Dynamic framework not embedded (High) | Xcode, dyld | Library name and searched paths | Name target and phase | P, IOS-06 | High | L | Low |
| W13 | Objective-C category method missing (Medium) | `ld`, runtime | Class and selector | Point to `-ObjC` | P, [KT-54722](https://youtrack.jetbrains.com/issue/KT-54722) | Medium | M | Low |
| W14 | Kotlin exception bypasses Swift `catch` (High) | Kotlin runtime | Names `@Throws` | Little | P, INT-01 | High | L | Low |
| W15 | Exception in a background coroutine (Medium) | Kotlin runtime | Stack trace | Which Swift call started it | U, [kotlinx.coroutines#2398](https://github.com/Kotlin/kotlinx.coroutines/issues/2398) is from 2020 | Low | H | Unknown |
| W16 | `suspend` called off the main thread (Low) | Kotlin runtime | Names the rule | Nothing | P, [KT-51297](https://youtrack.jetbrains.com/issue/KT-51297) fixed | High | L | None: obsolete |
| W17 | `PhaseScriptExecution` hides the error (Medium) | Gradle, Xcode | Full log holds it | Surface the first error | P, [KT-57418](https://youtrack.jetbrains.com/issue/KT-57418) | High | L | Low |
| W18 | No JDK inside Xcode or CI (Medium) | Shell, Xcode, Gradle | Clear message in the common case | Say where to set it | P, [KT-43240](https://youtrack.jetbrains.com/issue/KT-43240) | High | L | Low |
| W19 | Old sandboxed daemon stays alive (Medium) | Gradle, Xcode | Plugin message names the fix | Little | P, [gradle#27068](https://github.com/gradle/gradle/issues/27068) | High | L | Low |
| W20 | Kotlin, Xcode and SDK mismatch (High) | Gradle, cinterop, Xcode | Partial plugin warnings | Name the version pair to change | P, [KT-81239](https://youtrack.jetbrains.com/issue/KT-81239) | High | H | Medium, but costly to maintain |
| W21 | Rebuilt static library is not relinked (Medium) | Gradle | `UP-TO-DATE`, which looks healthy | Compare binary ages | R (case 5), [KT-90459](https://youtrack.jetbrains.com/issue/KT-90459) | High | M | Low: an agent solved it |

The research agents collected the links above; they were not all re-read by hand.

## 5. Reproduction evidence

**Candidates.** The five were picked from those predicted hardest for an agent: W06, W09, W01, W10 and W21 (cases 1 to 5). This choice favours BridgeCheck.

**Setup.** Intel Mac, Xcode 26.1, Kotlin 2.4.21, Gradle 8.14.9, `iosX64`, iOS 18.3 and 26.1 simulators. Scripts and instructions: [reproductions/diagnostic-intelligence](reproductions/diagnostic-intelligence/README.md).

**Trials.** Each agent got a copy of one failing project, its logs and a short symptom report in a developer's words. It could not build. Its access was limited by instruction, and the transcripts were then checked: no agent left its case folder, and the files-only agents used no binary tools.

| Arm | Model class | Tools | Counts for the gate |
|---|---|---|---|
| Files only | Sonnet, one fresh agent per case | Read and text search | Yes |
| With inspection | Sonnet, one fresh agent per case | Also `nm`, `otool`, `unzip` | No |
| Smaller model | Haiku, one agent for all five | Read and text search | No |

### Results

| Case and failure | Files only | With inspection | Smaller model | Deterministic signal (worked out by hand) | Control |
|---|---|---|---|---|---|
| 1. Library linked twice; app stops at launch | Cause right; fix works | Cause right; simpler fix works | Cause right; fix similar to a verified one, not built | Two images hold the library's state; one after the fix | Static framework: one image, launches |
| 2. Hard link to an iOS 26 class; dies on iOS 18.3 | Cause right; `-weak_framework UIKit` works | Same | Cause right; no working fix | Non-weak class reference below the deployment target; weak after the fix | Same build launches on iOS 26.1 |
| 3. Library's `-lz` dropped; link fails | Fix works; **did not find why** | Fix works; **stated reason is wrong** | Fix works; did not find why | Library records `-ObjC -lz`; a non-`-l` flag comes first | With `-lz -ObjC` published, the app links unchanged |
| 4. Transitive upgrade removes a function; crash | Cause right; fix works | Same | Cause partly right; no concrete fix | `IrLinkageError` plus the dependency graph | Without the upgrading library it launches |
| 5. Rebuilt library not relinked; old value | Cause right; fix works, and the next change is picked up | Same | Cause right; fix similar to a verified one, not built | Library newer than the binary that contains it | Clean build shows the new value |

Each files-only trial took about 15 to 25 seconds and 4 to 8 tool calls.

**Case 3 in detail.** Kotlin records `linkerOpts` in the published library and stops copying at the first flag that is not `-l` or `-framework`. The control proves it: swapping the two flags makes the unchanged app link. The agents added `-lz` to Xcode, which works but leaves the library's defect unreported. This is the one place where a rule said more than the agent.

**Limits.** One run per cell. Fixtures are a few files each, so finding the cause is easier than in a real project. The agents share public training knowledge of these issues. The deterministic column is what a tool *could* report; no tool was built, so its accuracy outside these fixtures is unknown.

## 6. Architecture and product positioning

The design that was considered:

```
collectors (Gradle problems, Xcode result bundle, klib manifests, symbol tables, crash report)
    -> one evidence model, keyed by target, architecture and path
    -> deterministic rules with stable IDs, quoting their evidence
    -> report as text or JSON; optional AI wording; re-check after the fix
```

It would be read-only and local, and would replace no tool. It is **not recommended**, because:

1. In these trials a general agent did the correlation itself.
2. Most structured inputs exist only after a build, which the agent can run and a read-only tool cannot.
3. Kotlin, Gradle and Xcode already emit structured problems, and these are improving.
4. A rule is easy to copy into an existing agent skill.
5. The input formats are unstable or undocumented, so upkeep has no natural end.

**What survives, if anything** (suggestions only; nothing was filed or posted):

- A warning from Kotlin when it drops linker options (case 3, [KT-85865](https://youtrack.jetbrains.com/issue/KT-85865)).
- Tracking `linkerOpts` libraries as link inputs (case 5, [KT-90459](https://youtrack.jetbrains.com/issue/KT-90459)).
- Forwarding more than one line of a Gradle failure to Xcode (inferred from plugin source, not tested).
- The case 2 and case 3 checks as entries in an existing agent skill pack.

## 7. Revised acceptance criteria (fixed in advance)

**Why the old gate is not reused.** VAL-01 compared BridgeCheck's text with the native error message. The real alternative today is a developer who also has a coding agent that can read the project and the log. A new product has to beat that.

**Baseline arm.** A fresh general coding agent (Sonnet class) gets a copy of the failing project and the native build or launch output. It gets no BridgeCheck documents, no hints and no web access, and may only read files. It must name the root cause and the exact change.

**BridgeCheck arm.** What a deterministic, read-only tool could state from the project files, logs and built artifacts. No tool exists, so this is worked out by hand and labelled as such.

**Scenarios.** Three to five, each reproduced by a real build or launch failure, with at least one control variant that works.

| ID | Criterion | Pass |
|---|---|---|
| C1 | Incremental diagnosis: the baseline fails to give a correct cause **and** a working fix, while deterministic evidence identifies the cause | At least 3 of 5 scenarios |
| C2 | Accuracy: the rule fires on the failing fixture and stays silent on every control, using read-only inputs | All scenarios counted under C1 |
| C3 | Remediation: the recommended fix is applied, then built and launched successfully | All scenarios counted under C1 |
| C4 | Correlation: the diagnosis needs evidence from two or more sources, none sufficient alone | At least 2 of the C1 scenarios |
| C5 | Developer benefit: outside KMP developers say they would use it on their own failures | At least 3 developers |

**Decision rule.**

| Result | Outcome |
|---|---|
| C1 to C4 pass | **B**, diagnostic intelligence layer |
| C1 to C3 pass, C4 fails | **A**, focused CLI |
| Anything else | **C**, stop |

C5 cannot be met by desk research. Until it is met, A or B allows developer interviews only, not implementation.

**Recorded but not gating:** what a smaller model does in the baseline arm, and how much work each baseline needed.

**Known bias.** Small fixtures make diagnosis easier for an agent than large real projects do. This favours the baseline and is weighed in the recommendation, but it does not change the pass marks.

### Results against the criteria

| ID | Required | Result | Verdict |
|---|---|---|---|
| C1 | Baseline fails, rule succeeds, in at least 3 of 5 | 0 of 5; 1 of 5 if case 3 is counted as a wrong cause | **Fail** |
| C2 | Rule fires on the fixture, silent on controls | Held for the signals in section 5, checked by hand | Cannot rescue C1 |
| C3 | Recommended fix builds and launches | Held for the fixes that were built | Cannot rescue C1 |
| C4 | At least 2 C1 scenarios need two or more sources | None; at most 1 under the strict count (case 3) | **Fail** |
| C5 | 3 outside developers would use it | Not tested | Not met |

## 8. Recommendation

| Option | Assessment |
|---|---|
| A. Focused CLI | Rejected. It needs C1, which failed |
| B. Cross-tool diagnostic intelligence layer | Rejected. C1 and C4 failed |
| **C. Stop** | **Recommended** |

The result is well clear of the pass mark: even the strict count is 1 against a required 3, on cases picked to favour BridgeCheck.

**What would justify looking again** (a new owner decision, with criteria fixed first):

- failures from real, large projects where an agent demonstrably gives wrong fixes; or
- a different hypothesis: a CI check that catches faults such as cases 2 and 5 **before** anyone sees a symptom. These trials all started from a reported symptom, so they say nothing about it. It would need evidence that teams hit such faults and want the check.

## 9. Implementation roadmap

None. The evidence does not support GO.
