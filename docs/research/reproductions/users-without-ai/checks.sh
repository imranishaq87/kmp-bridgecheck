#!/bin/bash
# Read-only probes over builds made by the two earlier run.sh scripts. Not a product.
# Usage: ./checks.sh <diagnostic-intelligence work dir> <kmp-06-07 work dir>
D=$1/fx; X=$2/xc
data(){ nm "$1" | awk '$2 ~ /^[bBsSdD]$/ {print $3}' | sort -u; }
shared(){ comm -12 <(data "$1") <(data "$2") | wc -l | tr -d ' '; }
for p in "$D"/*/; do
  d=$(basename "$p"); A=$p/out/products/Debug-iphonesimulator/App.app
  [ -f "$A/App" ] || continue
  ex=$A/App; [ -f "$A/App.debug.dylib" ] && ex=$A/App.debug.dylib
  fw=$A/Frameworks/Shared.framework/Shared
  if [ -f "$fw" ]; then echo "$d: data symbols in both app and framework = $(shared "$ex" "$fw")"; else echo "$d: static, one image"; fi
  n=0
  for f in "$A/App" "$A/App.debug.dylib" "$fw"; do
    [ -f "$f" ] && n=$((n + $(nm -m "$f" | grep -c '(undefined) external _OBJC_CLASS_$_UIGlassEffect')))
  done
  echo "$d: strong UIGlassEffect references = $n"
done
for A in "$X"/06-dynamic-debug/products/*/App.app; do
  fw=$A/Frameworks
  [ -f "$fw/First.framework/First" ] && echo "06-dynamic-debug (works): data symbols in both frameworks = $(shared "$fw/First.framework/First" "$fw/Second.framework/Second")"
done
