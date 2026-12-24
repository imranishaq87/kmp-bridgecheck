"""Read-only: which klibs record linker options that a static framework would partly drop?"""
import pathlib, sys, zipfile
total = with_opts = flagged = 0
names = set()
for root in sys.argv[1:]:
    for k in pathlib.Path(root).rglob("*.klib"):
        try:
            z = zipfile.ZipFile(k)
            m = next(n for n in z.namelist() if n.endswith("default/manifest"))
            text = z.read(m).decode("utf-8", "replace")
        except Exception:
            continue
        total += 1
        for line in text.splitlines():
            if not (line.startswith("linkerOpts") and "=" in line):
                continue
            opts = line.split("=", 1)[1].replace("\\ ", "\x00").split()
            if not opts:
                continue
            with_opts += 1
            i, dropped = 0, []
            while i < len(opts):
                if opts[i] == "-framework": i += 2
                elif opts[i].startswith("-l"): i += 1
                else: break
            dropped = [o for o in opts[i:] if o.startswith("-l") or o == "-framework"]
            if dropped:
                flagged += 1
                names.add(f"{k.name}: {' '.join(opts)[:120]}")
print(f"klibs={total} with_linkerOpts={with_opts} flagged={flagged}")
for n in sorted(names): print("  ", n)
