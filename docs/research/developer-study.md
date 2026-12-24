# Developer study: does a BridgeCheck report help without AI?

For the [non-AI audience evaluation](bridgecheck-users-without-ai.md). **Not yet run. Do not send this file to participants: it holds the answers.**

## Setup

- At least 6 developers who work on Android, iOS or KMP and do not use AI to debug. Include at least 3 juniors.
- Four cases: A = KMP-07, B = case 2, C = case 3, D = case 5. Projects come from the two `run.sh` scripts.
- Each person solves all four: two with the report, two without. Alternate which two, and the order.
- Everyone may use search and documentation. Nobody may use AI.
- Give the project, the error output and the symptom. Stop each case at 30 minutes.

Record: minutes until the cause is stated correctly, whether the fix builds and launches, ease from 1 to 5, and after all four, "would you install this and run it on your own project?".

**Pass:** median time with the report is at most half of that without, with no fewer correct fixes (H1), and at least 4 of 6 would install it (H2).

## Reports to hand out

Each holds only what a rule could derive from project files and build outputs. They are written by hand.

**A**
> `shared/build.gradle.kts` builds a **static** framework and uses SQLDelight. SQLDelight's `linkSqlite` setting has no effect on a static framework, so the app must link SQLite itself. Add `-lsqlite3` to Other Linker Flags of the app target. If your Swift code imports `SQLite3`, this may not apply.

**B**
> The app requires iOS 16.0, but it links strongly to `UIGlassEffect`, which exists from iOS 26.0. The reference comes from the library `surface-1.3.0`. On older iOS the app stops before any code runs, so a version check does not help. Link the framework that holds the class weakly: add `-weak_framework UIKit` to Other Linker Flags.

**C**
> The library `packer-2.1.0` records the linker options `-ObjC -lz`. For a static framework, Kotlin stops copying options at the first one that is not `-l` or `-framework`, so `-lz` was lost. Add `-lz` to Other Linker Flags and report the order to the library's author.

**D**
> `libscale.a` is newer than the framework that contains it. Gradle does not watch a library named only in `linkerOpts`, so it did not relink. Declare the file as an input of the link task, or rebuild from clean.

## Answer key

| Case | Correct cause | A working fix |
|---|---|---|
| A | Static framework ignores `linkSqlite` | `-lsqlite3`, a dynamic framework, or `import SQLite3` |
| B | Dependency links strongly to an iOS 26 class | `-weak_framework UIKit` |
| C | `-lz` is dropped because `-ObjC` comes first | `-lz` in Xcode, or flip the order in the library |
| D | The library is not a tracked link input | Declare the input, or clean build |
