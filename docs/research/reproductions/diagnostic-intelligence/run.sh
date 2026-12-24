#!/bin/bash
# Reproduce the five failures, apply each fix, and build the controls.
# Usage: GRADLE=/path/to/gradle-8.14.x/bin/gradle JAVA_HOME=/path/to/jdk-17 ./run.sh [work-dir]
# Needs an Intel Mac, Xcode with an iOS 18 simulator runtime and an iOS 26 one.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
: "${GRADLE:?set GRADLE to a Gradle 8.14 executable}"
export GRADLE_BIN="$GRADLE"
export GRADLE_FLAGS="--no-daemon --console=plain -Pkotlin.compiler.execution.strategy=in-process"
OLD_RT=${OLD_RT:-iOS-18-3}; NEW_RT=${NEW_RT:-iOS-26-1}
W=${1:-$(mktemp -d)}; mkdir -p "$W/logs"; W="$(cd "$W" && pwd)"; F=$W/fx
P=iosApp/App.xcodeproj/project.pbxproj
echo "work dir: $W"

sim(){ local f="$W/udid-$1"; [ -f "$f" ] || xcrun simctl create "bc2-$1" "iPhone 16" "com.apple.CoreSimulator.SimRuntime.$1" >"$f"; cat "$f"; }
cleanup(){ for f in "$W"/udid-*; do [ -f "$f" ] && xcrun simctl delete "$(cat "$f")" >/dev/null 2>&1; done; }
trap cleanup EXIT

# go <scenario-dir> [label] [runtime]
go(){
  local p="$F/$1" l=${2:-$1} u
  xcodebuild -project "$p/iosApp/App.xcodeproj" -target App -configuration Debug -sdk iphonesimulator -arch x86_64 \
    SYMROOT="$p/out/products" OBJROOT="$p/out/obj" build >"$W/logs/$l.build.log" 2>&1
  local code=$?
  echo "== $l: xcodebuild exit $code"
  grep -E '^(Undefined symbols|ld:|e:|error:)|_zlib' "$W/logs/$l.build.log" | head -4
  [ $code -eq 0 ] || return 0
  u=$(sim "${3:-$OLD_RT}")
  xcrun simctl boot "$u" >/dev/null 2>&1; xcrun simctl bootstatus "$u" >/dev/null
  xcrun simctl uninstall "$u" com.example.app >/dev/null 2>&1
  xcrun simctl install "$u" "$p/out/products/Debug-iphonesimulator/App.app"
  xcrun simctl launch --console-pty "$u" com.example.app >"$W/logs/$l.run.log" 2>&1
  grep -E '^(OK|theme=|zip=)|Trip|Fatal error|Symbol not found|IrLinkageError' "$W/logs/$l.run.log" | cut -c1-200 | head -3
}
publish(){ (cd "$W/$1/pub/$2" && "$GRADLE" $GRADLE_FLAGS publish -PrepoDir="$3" >"$W/logs/pub-$2.log" 2>&1) || { echo "publish $2 failed, see $W/logs/pub-$2.log"; exit 1; }; }
fresh(){ cp -R "$F/$1" "$F/$2"; rm -rf "$F/$2"/{build,out,.gradle,.kotlin}; }
sub(){ python3 -I -c 'import sys,pathlib; p=pathlib.Path(sys.argv[1]); t=p.read_text(); assert sys.argv[2] in t,(sys.argv[1],sys.argv[2]); p.write_text(t.replace(sys.argv[2],sys.argv[3]))' "$@"; }
relib(){ python3 -c 'import sys,pathlib; sys.path.insert(0,sys.argv[1]); import make; make.s5_library(pathlib.Path(sys.argv[2]),int(sys.argv[3]))' "$HERE" "$1" "$2"; }

rm -rf "$F" "$W/regen"
PYTHONDONTWRITEBYTECODE=1; export PYTHONDONTWRITEBYTECODE
python3 "$HERE/make.py" "$F" || exit 1
publish fx surface-1.3.0 "$F/s2/vendor/maven"
publish fx packer-2.1.0 "$F/s3/vendor/maven"
for l in units-1.0.0 units-2.0.0 tripcard-1.0.0 tripcard-1.1.0 mapview-3.0.0; do publish fx $l "$F/s4/vendor/maven"; done

echo "### failures"
for n in 1 2 3 4; do go s$n s$n-fail; done
go s2 s2-on-new-ios "$NEW_RT"
go s5 s5-before-change
relib "$F/s5" 1000; go s5 s5-fail

echo "### fixes"
fresh s1 F1a; sub "$F/F1a/$P" '"-ltelemetry", ' ''; go F1a
fresh s1 F1b; sub "$F/F1b/$P" '"-ltelemetry", ' ''
sub "$F/F1b/src/iosMain/kotlin/Report.kt" 'import telemetry.tl_ready' 'import telemetry.tl_ready
import telemetry.tl_start

fun startAnalytics(key: Int) = tl_start(key)'
sub "$F/F1b/iosApp/App.swift" 'tl_start(42)' 'ReportKt.startAnalytics(key: 42)'; go F1b
fresh s2 F2; sub "$F/F2/$P" '"-framework", "Shared"' '"-framework", "Shared", "-weak_framework", "UIKit"'; go F2; go F2 F2-on-new-ios "$NEW_RT"
fresh s3 F3; sub "$F/F3/$P" '"-framework", "Shared"' '"-framework", "Shared", "-lz"'; go F3
fresh s4 F4; sub "$F/F4/build.gradle.kts" 'tripcard:1.0.0' 'tripcard:1.1.0'; go F4
printf '\ntasks.withType<org.jetbrains.kotlin.gradle.tasks.KotlinNativeLink>().configureEach {\n    inputs.file("vendor/scale/lib/libscale.a")\n}\n' >>"$F/s5/build.gradle.kts"
go s5 F5
relib "$F/s5" 7; go s5 F5-second-change

echo "### controls"
fresh s1 K1; sub "$F/K1/build.gradle.kts" 'isStatic = false' 'isStatic = true'; go K1
python3 "$HERE/make.py" "$W/regen/fx" >/dev/null
sub "$W/regen/fx/pub/packer-2.1.0/src/nativeInterop/cinterop/packer.def" 'linkerOpts = -ObjC -lz' 'linkerOpts = -lz -ObjC'
fresh s3 K3; rm -rf "$F/K3/vendor/maven"; publish regen/fx packer-2.1.0 "$F/K3/vendor/maven"; go K3
fresh s4 K4
sub "$F/K4/build.gradle.kts" '            implementation("com.example:mapview:3.0.0")
' ''
sub "$F/K4/src/iosMain/kotlin/Home.kt" 'mapview.mapScale() + " | " + ' ''; go K4
fresh s5 K5; relib "$F/K5" 1000; go K5

echo "### signals a deterministic rule would use"
bin(){ echo "$F/$1/out/products/Debug-iphonesimulator/App.app"; }
for d in s1 F1a K1; do n=0; for f in "$(bin $d)"/App "$(bin $d)"/App.debug.dylib "$(bin $d)"/Frameworks/*.framework/*; do [ -f "$f" ] && nm "$f" 2>/dev/null | grep -qE ' [bBsSdD] _g_key$' && n=$((n+1)); done; echo "$d: images holding the library's state = $n"; done
for d in s2 F2; do for f in "$(bin $d)"/App "$(bin $d)"/App.debug.dylib; do [ -f "$f" ] && nm -m "$f" | grep UIGlassEffect | sed "s/^ */$d: /"; done; done
for d in s3 K3; do echo "$d: $(unzip -p "$F/$d"/vendor/maven/com/example/packer-iosx64/2.1.0/*cinterop*.klib default/manifest | grep linkerOpts)"; done
for d in s4-fail F4 K4; do echo "$d: IrLinkageError lines = $(grep -c IrLinkageError "$W/logs/$d.run.log")"; done
