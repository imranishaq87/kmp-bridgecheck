# Architecture

Status: Stage 0 recommendation, kept as a record. It was not built: the [validation gate](research/validation-gate.md) returned **NO-GO**, accepted by the owner on 2026-12-24.

Diagnostic IDs are defined in [the diagnostics catalog](diagnostics-catalog.md). Tasks are in [the roadmap](implementation-roadmap.md).

## 1. Decisions at a glance

| Topic | Decision |
|---|---|
| Form | Standalone command-line tool, Kotlin on the JVM, minimum Java 17 |
| Default behaviour | Reads files only. No Gradle, no project-level `xcodebuild`, no network |
| Apple artifacts | `otool` and `plutil` on macOS. `NOT_DETERMINABLE` elsewhere |
| Gradle files | Tolerant text parsing of literals. Anything hidden is reported as unknown |
| Compatibility data | Dated, source-linked JSON files shipped with the tool |
| Output | Text for people, versioned JSON for CI and other tools |
| AI or API | None |

## 2. Modules

Start small. Create a module only when its milestone begins.

| Gradle module | Created at | Contents |
|---|---|---|
| `core` | CLI foundation | Result model, rule interface, engine, file access, parsers, compatibility data, redaction, JSON report |
| `cli` | CLI foundation | Arguments, text output, exit codes |
| `pack-kmp` | KMP diagnostics | BC-KMP rules |
| `pack-ios` | iOS diagnostics | BC-IOS rules and the `otool` reader |
| `pack-android` | Android diagnostics | BC-AND rules |
| `pack-interop` | Not planned for the MVP | BC-INT rules, if one is approved |

Rules for boundaries:

- `cli` depends on `core` and the packs. Packs depend on `core` only, never on each other.
- Data that two packs need (versions, Xcode settings) is a fact in `core`.
- Packs are listed in one Kotlin file. There is no plugin loading, service discovery or dependency injection framework.
- A public API for third-party rules is out of scope until someone asks for it.

### Libraries

Keep to four small needs: argument parsing, JSON, TOML and property lists. Candidates are Clikt, kotlinx.serialization, tomlj and dd-plist. **Unresolved:** licence and maintenance checks belong to task FND-01. XML property lists must be parsed with external entities disabled.

## 3. Diagnostic engine

```
inputs -> collectors -> facts -> rules -> results -> report
```

1. **Inputs.** A project folder, plus optional `--app`, `--xcframework` and `--log` paths.
2. **Collectors** read files or run allowed commands. Each returns facts, or a reason why it could not.
3. **Facts** carry a value, its source (file and line, or command) and a confidence level.
4. **Rules** are pure functions from facts to results. They do no I/O.
5. **Report** sorts results by ID, then path.

```kotlin
sealed interface Fact<out T> {
    data class Known<T>(val value: T, val source: Source, val confidence: Confidence) : Fact<T>
    data class Unknown(val reason: String, val source: Source?) : Fact<Nothing>
}

interface Rule {
    val id: String
    fun appliesTo(facts: Facts): Boolean
    fun evaluate(facts: Facts): List<Result>
}
```

`Unknown` is a normal value, not an exception. A rule that needs an unknown fact must return `NOT_DETERMINABLE` and name what was missing. This is the main protection against false claims.

**Determinism.** The same inputs, tool version and data version give the same results. File lists are sorted. Results contain no timestamps, random values or absolute paths.

## 4. Commands

| Command | Purpose |
|---|---|
| `bridgecheck scan [path]` | Run all rules that apply. Accepts `--app`, `--xcframework`, `--log` |
| `bridgecheck rules` | List rules, evidence links and data dates |

Common options: `--format text|json`, `--output <file>`, `--fail-on failure|unsupported|warning`, `--xcode-version <version>`, `--no-exec`.

`--output` writes only to the path the user gives and refuses to overwrite an existing file. `--no-exec` turns off every external command.

## 5. Read-only strategy

Commands that only seem to be queries can write files. This was tested on 2026-12-24 with Xcode 26.1 and a small hand-written project (**ARCH-EXP-1**):

| Command | Observed effect |
|---|---|
| `xcodebuild -list`, project with one remote package | Resolved the package, created `Package.resolved` **inside the project**, and created a DerivedData folder |
| `xcodebuild -list`, no packages | Still created a `project.xcworkspace` folder in the project, and a DerivedData folder |
| `xcodebuild -showBuildSettings -json`, no packages | Same as above |
| `xcodebuild -list -disableAutomaticPackageResolution` | Failed for lack of `Package.resolved`, and still created the folders |
| `plutil -convert json -o - project.pbxproj` | Worked; output went to stdout |
| `swift package dump-package` | No new files in the package folder. Caches outside it were not checked |

So project-level `xcodebuild` commands are **not** read-only.

### What may run

| Group | Commands | Policy |
|---|---|---|
| Allowed by default | `xcodebuild -version`, `xcode-select -p`, `xcrun otool`, `plutil -convert json -o -` | Fixed argument lists. No shell. Time limit on each |
| Never in the MVP | `gradle`, `./gradlew`, `xcodebuild` with a project, `swift package`, `pod` | They run project code, write files or use the network |
| Possible later, opt-in | `swift package dump-package`, `xcodebuild -showBuildSettings` on a temporary copy | Needs its own design and an explicit flag |

- Running Gradle executes project code and writes `.gradle/` and `build/`. The user can run a build and pass its log.
- `xcrun` can write its own small cache in the system temp folder. This is outside the project and will be documented.
- BridgeCheck does not write caches or settings.
- A test takes a hash of every fixture before and after a scan and fails on any difference.

## 6. Reading project files

### Gradle

Version catalogs, `gradle-wrapper.properties` and `gradle.properties` are simple formats and are parsed fully. Build scripts are programs, so BridgeCheck reads only literal patterns:

1. Remove comments, keep strings, and track nested blocks.
2. Recognise a fixed list: `plugins {}` entries, `alias(libs.plugins.x)`, target calls such as `iosArm64()`, `binaries.framework {}`, `XCFramework(...)`, `isStatic = true`, `cocoapods {}`, dependency strings, `linkerOpts(...)`.
3. Resolve catalog aliases.
4. Record file and line for each fact.

| Situation | Result |
|---|---|
| Literal value | `Known`, high confidence |
| Value from a catalog | `Known`, high confidence |
| Documented default applies because the key is absent | `Known`, medium confidence |
| Plugin applied from `buildSrc` or `build-logic` | Scan those files too. If the link is unclear, `Unknown` |
| Loop, condition, function call or variable | `Unknown` |
| Binary or published convention plugin | `Unknown` |
| Groovy `build.gradle` | Same patterns in Groovy syntax, medium confidence |

An absent pattern is proof of absence only when no unknown plugin could have set it. Many real KMP projects use convention plugins, so **how often this parser reaches an answer is unproven**. Task VAL-02 measures it.

### Xcode

- `project.pbxproj` is an old-style property list. Read it in the JVM so that it works on every OS. On macOS, tests compare the result with `plutil`.
- Read `.xcconfig` files, following `#include`.
- Settings are combined in the order: target, target xcconfig, project, project xcconfig. `$(inherited)` is supported. Other variables make the value `Unknown`.
- Xcode's built-in defaults are not guessed. An absent key is reported as absent.
- Projects made by Tuist or XcodeGen may have no `.xcodeproj` in the repository. The result is then `NOT_DETERMINABLE`.

### Podfile and Package.swift

Both are programs. Search only for literal names and paths. Neither is executed.

## 7. Apple binaries

BridgeCheck uses Apple's tools instead of its own Mach-O parser:

- `otool -l` for platform, run paths and load commands. `lipo` cannot separate device and simulator arm64, and `vtool` rejects `.a` files (EXP-1).
- `otool -L` for library dependencies.
- The first bytes of a file for static archives, because `Info.plist` does not show linkage (EXP-4).

Text output can change between Xcode versions. The parser accepts only lines it knows and otherwise returns `Unknown`. Recorded output from each tested Xcode version is kept as test data. A JVM Mach-O reader is reconsidered only if Linux users ask for artifact checks.

## 8. Platform support

| Check | macOS | Linux | Windows |
|---|---|---|---|
| BC-AND-001, BC-AND-002 | Yes | Yes | Yes |
| BC-KMP-001, BC-KMP-002 | Yes | Yes | Yes |
| BC-KMP-003 | Yes | Xcode part only with `--xcode-version` | Same as Linux |
| BC-IOS-001 | Yes | Plist part only | Plist part only |
| BC-IOS-002 | Yes | No | No |
| BC-IOS-003, BC-IOS-004 | Yes | Yes | Yes |

"No" means `NOT_DETERMINABLE` with the reason, not a silent skip. Windows is tested in CI for paths and line endings, but is best effort until a user needs it.

BridgeCheck itself is plain JVM code. It does not need Kotlin/Native, so the end of Intel Mac support in Kotlin 2.5.0 (KMP-03) affects fixtures only.

## 9. Compatibility data

One JSON file per official source, in `core` resources:

```json
{
  "id": "kotlin-multiplatform-compatibility",
  "source": "https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html",
  "retrieved": "2026-12-24",
  "rows": [
    {
      "kotlin": { "min": "2.4.20", "max": "2.4.21" },
      "gradle": { "min": "7.6.3", "max": "9.7.0" },
      "agp": { "min": "8.5.2", "max": "9.3.1" },
      "xcode": { "maxTested": "26.4" }
    }
  ]
}
```

| Case | Result |
|---|---|
| Below a documented minimum | `UNSUPPORTED` |
| Inside the range | `PASSED_STATIC_CHECK` |
| Above a documented maximum | `WARNING`, "untested by the source" |
| Kotlin, Gradle or JDK version newer than every row | `NOT_DETERMINABLE`, "newer than the data" |
| Version falls between rows | `NOT_DETERMINABLE` |

- Every version result prints the source link and the date it was read.
- If the data is more than 90 days old, the report says so. The limit is a judgement, not a measured value.
- Data changes only through a reviewed commit and a new release. The tool never downloads it.
- Sources that disagree stay in separate files. The report shows both.
- KGP compares only major and minor Xcode numbers: 26.0.1 equals 26.0, and 26.1 is above it (checked in [VAL-01](research/validation-gate.md#8-corrections-to-earlier-documents)).

## 10. JSON report

```json
{
  "schemaVersion": "1.0",
  "tool": { "name": "bridgecheck", "version": "0.1.0" },
  "data": [
    { "id": "kotlin-multiplatform-compatibility", "retrieved": "2026-12-24" }
  ],
  "environment": { "os": "macos", "arch": "aarch64", "xcode": "26.1" },
  "summary": {
    "failure": 0,
    "unsupported": 0,
    "warning": 1,
    "notDeterminable": 1,
    "passedStaticCheck": 0
  },
  "results": [
    {
      "id": "BC-KMP-001",
      "variant": "missing-sqlite-flag",
      "status": "WARNING",
      "confidence": "high",
      "title": "Static framework without a SQLite linker flag",
      "explanation": "The static framework 'shared' uses SQLDelight. No SQLite linker flag was found in the target 'iosApp'.",
      "evidence": [
        { "file": "shared/build.gradle.kts", "line": 21, "text": "isStatic = true" },
        { "file": "gradle/libs.versions.toml", "line": 14, "text": "app.cash.sqldelight:native-driver" },
        { "file": "iosApp/iosApp.xcodeproj/project.pbxproj", "line": 310, "text": "OTHER_LDFLAGS" }
      ],
      "remediation": ["Add -lsqlite3 to Other Linker Flags of the target 'iosApp'."],
      "references": ["https://sqldelight.github.io/sqldelight/latest/multiplatform_sqlite/gradle/"]
    },
    {
      "id": "BC-KMP-002",
      "variant": "unknown-framework-declarations",
      "status": "NOT_DETERMINABLE",
      "confidence": "low",
      "title": "Several Kotlin frameworks in one app target",
      "explanation": "The module 'feature' applies a convention plugin that could not be read.",
      "evidence": [
        { "file": "feature/build.gradle.kts", "line": 2, "text": "id(\"acme.kmp\")" }
      ],
      "remediation": [],
      "references": []
    }
  ],
  "notApplicable": ["BC-IOS-004"],
  "errors": [],
  "disclaimer": "BridgeCheck did not build this project. A static pass does not mean the build is valid."
}
```

The values are illustrative. New optional fields raise the minor schema version. Removed or changed fields raise the major version. SARIF output is deferred until someone asks for it.

## 11. Errors and exit codes

| Exit code | Meaning |
|---|---|
| 0 | The scan finished and nothing reached the `--fail-on` level |
| 1 | At least one result reached the `--fail-on` level |
| 2 | Wrong arguments, or the input path does not exist |
| 3 | Internal error. Results may be incomplete |

- The default level is `failure`. `NOT_DETERMINABLE` never changes the exit code, but the summary always counts it.
- One broken file becomes an `Unknown` fact, not a crash.
- A rule that throws is recorded in `errors`, the other rules still run, and the exit code is 3.
- A command that is missing, fails or times out gives `Unknown` with the reason.
- Large files and logs are read as streams with a size limit. Reaching the limit is reported.

## 12. Privacy and redaction

- No network access, telemetry or accounts.
- Paths in reports are relative to the project. Paths outside it have the home folder replaced with `~`.
- Evidence text is limited to the matching part of a line.
- From the user's `gradle.properties`, only `org.gradle.java.home` is read. Other keys are never stored, because the file often holds secrets.
- Values are masked when the key looks secret (`token`, `password`, `secret`, `key`) and when a URL contains credentials.
- Masking can miss secrets. The documentation must tell users to review a report before sharing it.
- Symbolic links that leave the project are not followed.

## 13. Testing architecture

| Level | What it checks | Where |
|---|---|---|
| Unit | Parsers and rules, with facts built in code | Every OS |
| Fixture | Small projects in text form, compared with expected JSON | Every OS |
| Command output | Recorded `otool` output per Xcode version | Every OS |
| Apple | Artifacts made by a script with `clang`, `swiftc` and `xcodebuild -create-xcframework` | macOS |
| Real build | The fixture really fails with the native message | macOS or Android, on a schedule |
| Read-only | Hash of the project before and after a scan | Every OS |

Every rule needs at least four fixtures: a positive case, a negative case, a near miss that must not trigger, and an undeterminable case. A rule cannot ship until a real build or a recorded experiment has shown the failure it describes.

## 14. Unresolved

| Question | Resolved by |
|---|---|
| How often literal parsing reaches an answer in real KMP projects | VAL-02 |
| Library choices, and the Kotlin and Gradle versions for BridgeCheck itself | FND-01 |
| Whether users want a native binary instead of a JVM distribution | Feedback after 0.1.0 |
| Project licence and final name. The name is shared by several small projects | Owner |
