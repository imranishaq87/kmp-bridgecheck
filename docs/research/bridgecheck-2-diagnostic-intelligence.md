# BridgeCheck 2.0: diagnostic intelligence research

Status: **in progress.** Only the acceptance criteria below are written. They were committed before any new research or experiment, so that results cannot shape them.

The Stage 0 findings and the [VAL-01 NO-GO](validation-gate.md) are the baseline and are not changed by this work.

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
