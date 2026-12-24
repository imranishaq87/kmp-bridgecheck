# BridgeCheck for developers without AI coding agents

Checked 2026-12-24. A separate target-user evaluation. It does not change [VAL-01](validation-gate.md) or the [diagnostic-intelligence study](bridgecheck-2-diagnostic-intelligence.md). No product code exists.

## Answer

**Not shown. Do not build it yet. One small study with real developers could settle it.**

- **The earlier NO-GO was not mainly about AI.** VAL-01 compared BridgeCheck with raw Gradle and Xcode errors, which is this audience's situation, and found 4 wins in 18 (1 confirmed).
- **The best argument in favour is juniors.** VAL-01 did not count "explains it better" as a win. Its own [looser readings](validation-gate.md#6-score) reach 6 or more. Whether plainer explanations save a junior real time can only be measured with juniors.
- **The faults BridgeCheck handles distinctively appear rare; the common ones are findable.** The flag-order check was silent on all 806 cached libraries. Missing SQLite linking and duplicate Kotlin frameworks have public fixes.
- **"Cannot afford AI" is a weak segment.** Google lists Agent Mode, which reads a project and runs builds, in the [free tier of Gemini in Android Studio](https://developer.android.com/studio/gemini/feature-comparison). It was not tested here. "Will not upload code" and "needs repeatable CI results" are firmer reasons.
- **Time, ease of use and willingness to install were not measured.** No developer took part.

The second rebuild was stopped early at the owner's request, after 9 of its 10 builds.

## Pass marks (written before the new tests)

**Not blind.** The author already knows the seven reproduced fixtures, their raw output and several of the signals. These marks limit moving the target; they do not remove hindsight.

**Cases:** KMP-07, KMP-06 and diagnostic-intelligence cases 1 to 5. No new cases.

| ID | Desk criterion | Pass |
|---|---|---|
| N1 | **Gap:** neither the native output nor the pages found by searching its error text gives both the cause and a working fix | At least 3 of 7 |
| N2 | **Detectable:** a deterministic, read-only check fires on the failing build and stays silent on every working build | At least 3 gap cases |
| N3 | **Not already free:** no existing compiler setting, Xcode setting or free tool reports it as well | At least 3 of those |

| ID | Human criterion | Pass |
|---|---|---|
| H1 | Developers not using AI find the cause in at most half the median time with a BridgeCheck report, with no fewer correct fixes | At least 6 developers |
| H2 | They say they would install it and run it on their own project | At least 4 of 6 |
| H3 | Each check in a first release has public reports from separate developers | At least 5 per check |

**Decision rule.** Any of N1 to N3 fails: NO-GO for this audience. N1 to N3 pass: worth testing with developers, not worth building yet. Building needs H1 to H3 as well.

**Cannot be measured by desk research:** human time, ease of use and willingness to install. No simulated developer will stand in for them.

## Results

### Three workflows on the seven reproduced cases

"Raw + docs" records whether public pages found by searching the error give both cause and fix. It tests findability, not a person. "BridgeCheck" is what a rule could report, worked out by hand; no tool exists. "AI agent" is the earlier files-only trial.

| Case | Raw errors + docs | BridgeCheck (hypothetical) | AI agent |
|---|---|---|---|
| KMP-07 SQLite, static framework | Symbols and SQLite library named; partial pages | Names the setting and fix. Known false alarm with `import SQLite3` | Not trialled |
| KMP-06 two static frameworks | Messages link the issue; cause and fix on related pages | Adds little | Not trialled |
| 1. Library linked twice | Only the app's own message; no useful page | Simple check also fires on a working app | Working fix |
| 2. Hard link to iOS 26 class | dyld names the class; no page could be read | Can find it before launch; needs an SDK version table, not built | Working fix |
| 3. Dropped `-lz` | Symbol named; **no page explains why** | **Names the cause** | Working fix, cause missed |
| 4. Upgrade removes a function | Exception names the function; partial pages | Only repeats the runtime error | Working fix |
| 5. Stale static library | Nothing printed; partial pages | Compares file times; a `touch` would raise a false alarm | Working fix |

| Measure | Raw + docs | BridgeCheck | AI agent |
|---|---|---|---|
| Diagnosis accuracy | Not measured with people | Not measured: no tool | 4 of 5 causes, 5 of 5 fixes |
| Time to cause | Not measured | Not measured | About 15 to 25 seconds |
| Fix correctness | Not measured | Fixes checked by building, but chosen by the author | 5 of 5 built and launched |
| Ease of use | Not measured | Not measured | Not measured |

### Deterministic checks, probed with existing tools

Scripts: [reproductions/users-without-ai](reproductions/users-without-ai/). The builds come from the two earlier `run.sh` scripts.

| Check | Fires on the fault | Quiet on working builds | Verdict |
|---|---|---|---|
| Same data symbol in two images | Yes (case 1) | **No:** 2,268 shared symbols in the working two-framework app (KMP-06 dynamic) | Fails as written. A narrower version is untested |
| Library flag order loses `-l` | Yes (case 3) | Yes: flipped-order control, and 0 of 806 cached libraries (30 record linker options) | Holds |
| Newer-OS class strongly linked | Yes (case 2), searched **by name** | Yes, for that one name | The general rule was not built or tested |
| Library newer than the binary | Seen on the stale build during the trials | Yes on clean builds | Weak: file times mislead |
| Upgrade removes a function | Only at launch | - | Compiler log-level setting **not tested** |
| Static framework without `-lsqlite3` | Yes | No with `import SQLite3` | Needs "cannot determine" |

### Pass marks

| ID | Result | Verdict |
|---|---|---|
| N1 gap, 3 of 7 | 5 of 7 if a partial page counts as a gap; only 2 found nothing usable | **Pass, weakly.** A main chat archive refused automated reading |
| N2 detectable, 3 gap cases | 1 holds (case 3). Cases 2, 5 and KMP-07 are partial; case 1 failed | **Not met** |
| N3 not already free | No existing tool seen for cases 3 and 5; case 4 untested | Not reached |
| H1, H2 | No developers | Not tested |
| H3, 5 reports per check | Cases 1, 3 and 5 rest on one to three known reports each; not searched exhaustively | Not met on what was collected |

By the decision rule, N2 is not met, so this is **NO-GO for building now**. Unlike a clean failure, N2 is partly unmet because narrower rules were never tested.

## The seven questions

| Question | Answer |
|---|---|
| Value without AI? | Plausible in a few cases; not demonstrated with a person |
| Faster understanding? | Unknown. Needs the study |
| More actionable than raw errors? | For some cases, yes (3, 5, KMP-07). VAL-01 found this in 4 of 18 |
| Catches faults before launch? | In principle for cases 1, 2 and 5, which build cleanly. Only tested as hand probes, with the problems above |
| Hard to find by hand? | Flag order (case 3), newer-OS class inside a dependency (case 2), stale library (case 5) |
| Minimum first release? | See below |
| Would developers install it? | Unknown, and the one comparable number is small: [KDoctor](https://formulae.brew.sh/formula/kdoctor), an environment checker from JetBrains, had 63 Homebrew installs in 30 days |

**Minimum set, if the study passes.** Favour common faults with a clear message gap over clever rare ones: missing SQLite linking (KMP-07), the misleading `.swiftinterface` message (IOS-04, the one confirmed VAL-01 win), a framework not embedded (IOS-06), and a Gradle and JDK mismatch (AND-01). IOS-06, IOS-04 and AND-01 were not re-tested here.

## Recommendation

1. **Do not start a CLI now.**
2. **Run the [developer study](developer-study.md)** if this audience matters to you. It needs six developers and about an hour each, and no product code: the BridgeCheck reports are written by hand.
3. **If it passes, build only the checks the study showed helping.** If it does not, stop for good.
4. A free alternative to a product: offer checks 2 and 3 and the KMP-07 note to existing projects. Nothing has been posted.

## Limits

- No developer took part, so nothing here shows what a person would do faster.
- The pass marks are not blind, and were not committed before testing. A SHA-256 of the first version (`5098c74a…`) was recorded in the working session only.
- Searches used one engine and two queries per error. Several sites refused automated reading. Quotes and counts from web pages came through a summarising reader and were not all re-checked by hand.
- The KMP-06 umbrella variant was not rebuilt.
- Fixtures are tiny, and were chosen earlier to be hard for AI agents, not to be typical for beginners.
- About 16% of developers said they use no AI tools and do not plan to ([Stack Overflow 2025](https://survey.stackoverflow.co/2025/ai)). It is not specific to KMP and does not say why.
