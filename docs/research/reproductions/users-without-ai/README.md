# Probes for the non-AI audience evaluation

See [the evaluation](../../bridgecheck-users-without-ai.md). These are throwaway research scripts, not BridgeCheck.

First build the fixtures with [diagnostic-intelligence/run.sh](../diagnostic-intelligence/README.md) and [kmp-06-07/run.sh](../kmp-06-07/README.md), giving each a work directory. Then:

```bash
./checks.sh /path/to/diagnostic-work-dir /path/to/kmp-06-07-work-dir
```

```bash
python3 -I klibscan.py ~/.gradle/caches/modules-2 ~/.konan
```

Results on 2026-12-24 (Intel Mac):

- Shared data symbols between app and framework: 1 on the failing case 1 build (`_g_key`), 0 on the other dynamic builds.
- Between the two frameworks of the working KMP-06 dynamic build: 2268.
- Strong `UIGlassEffect` reference: 1 on the failing case 2 build, 0 on the other finished builds.
- `klibscan.py`: `klibs=806 with_linkerOpts=30 flagged=0`. The count depends on what a machine has cached.
