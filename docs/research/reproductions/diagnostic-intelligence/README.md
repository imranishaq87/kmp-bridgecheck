# Reproducing the five diagnostic-intelligence failures

Evidence for [BridgeCheck 2.0, section 5](../../bridgecheck-2-diagnostic-intelligence.md#5-reproduction-evidence).

## Requirements

- Intel Mac. The fixtures target `iosX64`, and Apple Silicon was not validated.
- Xcode 26.1 with simulator runtimes iOS 18.3 and iOS 26.1.
- Gradle 8.14.x, JDK 17, Python 3. Kotlin 2.4.21 is downloaded by Gradle.

## Run

```bash
GRADLE=/path/to/gradle-8.14.x/bin/gradle JAVA_HOME=/path/to/jdk-17 ./run.sh
```

An optional argument sets the work directory; otherwise a new temporary one is used and left in place. `OLD_RT` and `NEW_RT` select other runtimes. The script creates temporary simulators and deletes them when it exits.

`make.py` writes the projects and the source of the local libraries. `run.sh` publishes those libraries, builds and launches the five failures, applies each fix, builds the controls, then prints the signals a rule would use. Recorded output: [results.txt](results.txt).

## Scenarios

| Folder | Fault | Expected failure | Fixes | Control |
|---|---|---|---|---|
| `s1` | One static library linked into the framework and the app | "analytics not ready" at launch | `F1a`, `F1b` | `K1` static framework |
| `s2` | Library refers strongly to `UIGlassEffect` | `Symbol not found` on iOS 18 | `F2` | The iOS 26 run |
| `s3` | Published `linkerOpts = -ObjC -lz` loses `-lz` | Undefined `_zlibVersion` | `F3` | `K3` flags swapped |
| `s4` | A transitive upgrade removes a function | `IrLinkageError` | `F4` | `K4` without the upgrader |
| `s5` | A `linkerOpts` library is not a tracked input | Old value after a green build | `F5` | `K5` clean build |

`F5-second-change` must fail with `got 7`: that proves the new input is tracked.

## Trial prompt

Each agent saw one folder holding `PROBLEM.md`, `xcodebuild.log`, `launch.log` (except case 3) and `project/`, and was told:

> A developer needs help with a Kotlin Multiplatform iOS app. Find the root cause and the exact change that fixes it. Only read text files. Do not run builds or any tool that inspects binaries or archives. No web. Read nothing outside that folder. Do not modify anything.

Symptom reports: (1) "The app builds, then stops at launch with 'analytics not ready', although main() starts the analytics library first." (2) "The app works on an iOS 26.1 simulator but dies immediately at launch on an iOS 18.3 simulator. It must keep supporting iOS 16 and later." (3) "The Xcode build fails." (4) "The Xcode build succeeds but the app crashes at launch." (5) "I changed vendor/scale/src/scale.c to return 1000 instead of 100, rebuilt libscale.a, and rebuilt the app. The build succeeds, but the app still gets 100."

Agent answers vary between runs, so a repeat may not match exactly.
