# Progress

## Current stage

**Stage 0 (evidence-based validation): complete.** No production code exists.

## Completed tasks

| ID | Task | Commit |
|---|---|---|
| S0-01 | Six Stage 0 documents and this record | `6e99bc4` |

Documents: [product scope](product-scope.md), [evidence catalog](research/evidence-catalog.md), [competitor analysis](research/competitor-analysis.md), [diagnostics catalog](diagnostics-catalog.md), [architecture](architecture.md), [roadmap](implementation-roadmap.md).

## Commit and tag history

| Item | Value |
|---|---|
| Research commit | `6e99bc4` docs: add Stage 0 product validation research |
| Milestone tag | `v0.1.0-stage0-research` |
| Branch | `develop` |

## Validation results (2026-12-24)

| Check | Result |
|---|---|
| GitHub and YouTrack issues cited by the research | Re-queried; all resolved with matching titles |
| Other external URLs | HTTP 200, except InfoQ (405) and Capterra (403), which refuse automated checks |
| Local links, anchors, evidence, diagnostic and fixture IDs | No broken references; 43 evidence entries, all answered in the diagnostics catalog |
| Reproduction | Only the experiments in the evidence catalog and architecture. **No Gradle, Kotlin or Android build was run** |

## Key decisions

- MVP focus: KMP teams shipping to iOS (recommendation).
- MVP rules: BC-KMP-001, BC-IOS-002, BC-KMP-002, BC-IOS-004, BC-IOS-001, BC-AND-001, BC-KMP-003, BC-IOS-003. BC-AND-002 only if it passes the gate.
- Default run never executes Gradle or project-level `xcodebuild`.
- Milestone order: foundation, KMP, iOS, Android, MVP.

## Outstanding decisions

| Decision | Resolved by |
|---|---|
| Accept the KMP-first focus and milestone order | Owner |
| Whether BridgeCheck beats native messages often enough to build | VAL-01 |
| Whether KMP-06 and KMP-07 still fail on current Kotlin | KMP-D1 |
| Licence and product name | Owner, before 0.1.0 |
| Creating `main`: the repository was empty, so only `develop` was pushed and it is the only branch. Making a `main` branch needs approval | Owner |

## Environment notes

- Intel Mac, Xcode 26.1, JDK 23; no system Gradle or `kotlinc`; Android SDK platforms 34 to 37.1.
- Kotlin 2.5.0 does not build Kotlin/Native on Intel Mac hosts. Local KMP fixtures need Kotlin 2.4.21 or earlier; 2.5.0 needs Apple silicon.
- Git identity is set in this repository's local configuration. The global identity is different, so check it in any new clone.

## Next task

**VAL-01:** write `docs/research/validation-gate.md`, comparing native error messages with BridgeCheck's proposed output for the 18 cases in the [roadmap](implementation-roadmap.md#3-validation-gate), and record go or no-go. No code, build tools or downloads are needed.
