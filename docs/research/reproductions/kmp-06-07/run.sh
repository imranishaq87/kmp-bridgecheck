#!/bin/bash
# Reproduces KMP-07 and KMP-06 on an Intel Mac with an iOS Simulator. Takes several minutes.
#   GRADLE=/path/to/gradle-8.14.x/bin/gradle JAVA_HOME=/path/to/jdk17 ./run.sh [work-dir]
# Set GRADLE_USER_HOME, GRADLE_RO_DEP_CACHE and KONAN_DATA_DIR to keep your own caches untouched.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${1:-$(mktemp -d)}"
: "${GRADLE:?path to a gradle 8.14.x executable}" "${JAVA_HOME:?path to JDK 17}"
export JAVA_HOME
export GRADLE_BIN="$GRADLE"
export GRADLE_FLAGS="--no-daemon --console=plain -Pkotlin.compiler.execution.strategy=in-process"
LOGS="$WORK/logs"; mkdir -p "$LOGS"
python3 "$HERE/make.py" "$WORK/fx" || exit 1

UDID=$(xcrun simctl create bridgecheck-repro "iPhone 16" ${SIM_RUNTIME:-com.apple.CoreSimulator.SimRuntime.iOS-18-3}) || exit 1
trap 'xcrun simctl delete "$UDID"' EXIT
xcrun simctl boot "$UDID" && xcrun simctl bootstatus "$UDID" >/dev/null

# variant <name> <fixture> <app-dir> <Configuration> [xcodebuild settings...]
variant() {
  local name=$1 fx="$WORK/fx/$2" app=$3 conf=$4; shift 4
  rm -rf "$fx"/build/xcode-frameworks "$fx"/*/build/xcode-frameworks
  xcodebuild -project "$fx/$app/App.xcodeproj" -target App -configuration "$conf" -sdk iphonesimulator -arch x86_64 \
    SYMROOT="$WORK/xc/$name/products" OBJROOT="$WORK/xc/$name/obj" "$@" build >"$LOGS/$name.log" 2>&1
  local code=$?
  echo "== $name: xcodebuild exit $code, undefined sqlite symbols $(grep -c '^  "_sqlite3_' "$LOGS/$name.log"), duplicate symbol warnings $(grep -c '^ld: warning: duplicate symbol' "$LOGS/$name.log")"
  [ $code -eq 0 ] || return 0
  xcrun simctl uninstall "$UDID" dev.repro.app >/dev/null 2>&1
  xcrun simctl install "$UDID" "$WORK/xc/$name/products/$conf-iphonesimulator/App.app"
  xcrun simctl launch --console-pty "$UDID" dev.repro.app >"$LOGS/$name.run.log" 2>&1
  grep -E '^noteCount=|^hello from|runtime assert|Library not loaded' "$LOGS/$name.run.log" | sed 's/^/   launch: /'
}

variant 07-static-debug   kmp07 iosApp Debug
variant 07-static-release kmp07 iosApp Release
variant 07-static-flag    kmp07 iosApp Debug 'OTHER_LDFLAGS=-framework Shared -lsqlite3'
variant 07-dynamic        kmp07 iosApp Debug EXTRA_GRADLE_FLAGS=-PstaticFramework=false
cp "$WORK/fx/kmp07/iosApp/App.swift" "$WORK/App.swift.orig"
printf 'import SQLite3\n' | cat - "$WORK/App.swift.orig" >"$WORK/fx/kmp07/iosApp/App.swift"
variant 07-swift-import   kmp07 iosApp Debug
cp "$WORK/App.swift.orig" "$WORK/fx/kmp07/iosApp/App.swift"

variant 06-static-debug   kmp06 iosApp Debug
variant 06-static-release kmp06 iosApp Release
variant 06-dynamic-debug  kmp06 iosApp Debug EXTRA_GRADLE_FLAGS=-PstaticFramework=false
variant 06-no-cache       kmp06 iosApp Debug EXTRA_GRADLE_FLAGS=-PnoCache=true
variant 06-umbrella       kmp06 iosAppUmbrella Debug
echo "logs: $LOGS"
