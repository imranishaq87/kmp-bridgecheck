"""Generate five KMP failure fixtures (Intel iOS simulator).

Usage: python3 make.py <work-dir>
  <work-dir>/pub/  publisher projects and library sources (NOT part of any app project)
  <work-dir>/sN/   one app project per scenario
"""
import pathlib
import subprocess
import sys

KOTLIN = "2.4.21"
SDK_TARGET = "x86_64-apple-ios16.0-simulator"

SETTINGS = """pluginManagement {
    repositories { gradlePluginPortal(); mavenCentral(); google() }
}
dependencyResolutionManagement {
    repositories {
        maven { url = uri("vendor/maven") }
        mavenCentral(); google()
    }
}
rootProject.name = "shared"
"""


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def clib(directory, name, header, source):
    """Compile one C file into a simulator static library."""
    write(directory / f"include/{name}.h", header)
    write(directory / f"src/{name}.c", source)
    (directory / "lib").mkdir(parents=True, exist_ok=True)
    obj = directory / f"lib/{name}.o"
    sdk = subprocess.check_output(["xcrun", "--sdk", "iphonesimulator", "--show-sdk-path"], text=True).strip()
    subprocess.check_call(["xcrun", "clang", "-target", SDK_TARGET, "-isysroot", sdk, "-I", str(directory / "include"),
                           "-c", str(directory / f"src/{name}.c"), "-o", str(obj)])
    lib = directory / f"lib/lib{name}.a"
    lib.unlink(missing_ok=True)
    subprocess.check_call(["xcrun", "libtool", "-static", "-o", str(lib), str(obj)])
    obj.unlink()


def shared_build(static, extra_target="", dependencies="", tail=""):
    deps = f"""    sourceSets {{
        iosMain.dependencies {{
{dependencies}
        }}
    }}
""" if dependencies else ""
    return f"""plugins {{
    kotlin("multiplatform") version "{KOTLIN}"
}}

kotlin {{
    iosX64 {{
        binaries.framework {{
            baseName = "Shared"
            isStatic = {"true" if static else "false"}
        }}
{extra_target}    }}
{deps}}}
{tail}"""


def xcode(app, ldflags=("-framework", "Shared"), bridging=None, extra=""):
    ids = iter(f"AA{n:022X}" for n in range(1, 100))
    project, group, src, buildfile, product, target, sources, plist, tlist, pd, pr, td, tr, script = (next(ids) for _ in range(14))
    flags = ", ".join(f'"{f}"' for f in ("$(inherited)",) + tuple(ldflags))
    header = f'SWIFT_OBJC_BRIDGING_HEADER = "{bridging}"; ' if bridging else ""
    common = "SDKROOT = iphoneos; IPHONEOS_DEPLOYMENT_TARGET = 16.0; SWIFT_VERSION = 5.0; ENABLE_USER_SCRIPT_SANDBOXING = NO;"
    settings = (
        "PRODUCT_NAME = App; PRODUCT_BUNDLE_IDENTIFIER = com.example.app; GENERATE_INFOPLIST_FILE = YES; "
        "INFOPLIST_KEY_UILaunchScreen_Generation = YES; CODE_SIGNING_ALLOWED = NO; "
        'LD_RUNPATH_SEARCH_PATHS = ("$(inherited)", "@executable_path/Frameworks"); '
        'FRAMEWORK_SEARCH_PATHS = ("$(inherited)", "$(SRCROOT)/../build/xcode-frameworks/$(CONFIGURATION)/$(SDK_NAME)"); '
        f"{header}{extra}OTHER_LDFLAGS = ({flags});"
    )
    run = 'cd \\"$SRCROOT/..\\" && \\"$GRADLE_BIN\\" $GRADLE_FLAGS :embedAndSignAppleFrameworkForXcode'
    pbx = f"""// !$*UTF8*$!
{{ archiveVersion = 1; classes = {{}}; objectVersion = 56; objects = {{
{project} = {{isa = PBXProject; buildConfigurationList = {plist}; compatibilityVersion = "Xcode 14.0"; mainGroup = {group}; productRefGroup = {group}; projectDirPath = ""; projectRoot = ""; targets = ({target}); }};
{group} = {{isa = PBXGroup; children = ({src}, {product}); sourceTree = "<group>"; }};
{src} = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = App.swift; sourceTree = "<group>"; }};
{product} = {{isa = PBXFileReference; explicitFileType = wrapper.application; path = App.app; sourceTree = BUILT_PRODUCTS_DIR; }};
{buildfile} = {{isa = PBXBuildFile; fileRef = {src}; }};
{sources} = {{isa = PBXSourcesBuildPhase; files = ({buildfile}); }};
{script} = {{isa = PBXShellScriptBuildPhase; name = "Compile Kotlin"; shellPath = /bin/sh; shellScript = "{run}\\n"; alwaysOutOfDate = 1; }};
{target} = {{isa = PBXNativeTarget; name = App; productName = App; productReference = {product}; productType = "com.apple.product-type.application"; buildConfigurationList = {tlist}; buildPhases = ({script}, {sources}); buildRules = (); dependencies = (); }};
{plist} = {{isa = XCConfigurationList; buildConfigurations = ({pd}, {pr}); defaultConfigurationName = Debug; }};
{tlist} = {{isa = XCConfigurationList; buildConfigurations = ({td}, {tr}); defaultConfigurationName = Debug; }};
{pd} = {{isa = XCBuildConfiguration; name = Debug; buildSettings = {{{common} ONLY_ACTIVE_ARCH = YES; SWIFT_OPTIMIZATION_LEVEL = "-Onone"; }}; }};
{pr} = {{isa = XCBuildConfiguration; name = Release; buildSettings = {{{common}}}; }};
{td} = {{isa = XCBuildConfiguration; name = Debug; buildSettings = {{{settings}}}; }};
{tr} = {{isa = XCBuildConfiguration; name = Release; buildSettings = {{{settings}}}; }};
}}; rootObject = {project}; }}
"""
    write(app / "iosApp/App.xcodeproj/project.pbxproj", pbx)


def library(pub, name, version, code, deps="", cinterop=None):
    """A publisher project. Returns the directory; publish it with `gradle publish` and -PrepoDir=..."""
    root = pub / f"{name}-{version}"
    write(root / "settings.gradle.kts", SETTINGS.replace('"vendor/maven"', 'providers.gradleProperty("repoDir").get()').replace('"shared"', f'"{name}"'))
    interop = ""
    if cinterop:
        write(root / f"src/nativeInterop/cinterop/{name}.def", cinterop)
        interop = f'        compilations.getByName("main").cinterops.create("{name}")\n'
    sources = f"""    sourceSets {{
        iosMain.dependencies {{
{deps}
        }}
    }}
""" if deps else ""
    write(root / "build.gradle.kts", f"""plugins {{
    kotlin("multiplatform") version "{KOTLIN}"
    `maven-publish`
}}

group = "com.example"
version = "{version}"

kotlin {{
    iosX64 {{
{interop}    }}
{sources}}}

publishing {{
    repositories {{ maven {{ url = uri(providers.gradleProperty("repoDir").get()) }} }}
}}
""")
    write(root / "src/iosMain/kotlin/Api.kt", code)
    return root


def app_swift(app, body, imports="import Shared"):
    write(app / "iosApp/App.swift", f"""{imports}

@main
struct Main {{
    static func main() {{
{body}
    }}
}}
""")


def s1(out):
    """A native library linked into the Kotlin framework and into the app."""
    app = out / "s1"
    write(app / "settings.gradle.kts", SETTINGS)
    clib(app / "vendor/telemetry", "telemetry",
         "void tl_start(int key);\nint tl_ready(void);\n",
         '#include "telemetry.h"\nstatic int g_key;\nvoid tl_start(int key) { g_key = key; }\nint tl_ready(void) { return g_key != 0; }\n')
    write(app / "src/nativeInterop/cinterop/telemetry.def",
          "headers = telemetry.h\nstaticLibraries = libtelemetry.a\n")
    write(app / "build.gradle.kts", shared_build(False, extra_target="""        compilations.getByName("main").cinterops.create("telemetry") {
            includeDirs("vendor/telemetry/include")
            extraOpts("-libraryPath", "$projectDir/vendor/telemetry/lib")
        }
"""))
    write(app / "src/iosMain/kotlin/Report.kt",
          "@file:OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)\n\nimport telemetry.tl_ready\n\nfun canReport(): Boolean = tl_ready() != 0\n")
    write(app / "iosApp/Bridging.h", '#include "telemetry.h"\n')
    app_swift(app, """        tl_start(42)
        guard ReportKt.canReport() else { fatalError("analytics not ready") }
        print("OK")""")
    xcode(app, ldflags=("-ltelemetry", "-framework", "Shared"), bridging="Bridging.h",
          extra='HEADER_SEARCH_PATHS = ("$(SRCROOT)/../vendor/telemetry/include"); LIBRARY_SEARCH_PATHS = ("$(SRCROOT)/../vendor/telemetry/lib"); ')


def s2(out):
    """A dependency strongly links an OS class that older iOS lacks."""
    library(out / "pub", "surface", "1.3.0", """@file:OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)

import kotlinx.cinterop.useContents
import platform.Foundation.NSProcessInfo
import platform.UIKit.UIGlassEffect

fun backdropName(): String {
    val major = NSProcessInfo.processInfo.operatingSystemVersion.useContents { majorVersion }
    return if (major >= 26) UIGlassEffect().description() ?: "glass" else "plain"
}
""")
    app = out / "s2"
    write(app / "settings.gradle.kts", SETTINGS)
    write(app / "build.gradle.kts", shared_build(True, dependencies='            implementation("com.example:surface:1.3.0")'))
    write(app / "src/iosMain/kotlin/Theme.kt", "fun themeName(): String = backdropName()\n")
    app_swift(app, """        print("theme=\\(ThemeKt.themeName())")
        print("OK")""")
    xcode(app)


def s3(out):
    """Linker options in a published .def are dropped from a static framework."""
    library(out / "pub", "packer", "2.1.0", """@file:OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)

import kotlinx.cinterop.toKString
import packer.zlibVersion

fun packerVersion(): String = zlibVersion()?.toKString() ?: ""
""", cinterop="linkerOpts = -ObjC -lz\n---\nconst char *zlibVersion(void);\n")
    app = out / "s3"
    write(app / "settings.gradle.kts", SETTINGS)
    write(app / "build.gradle.kts", shared_build(True, dependencies='            implementation("com.example:packer:2.1.0")'))
    write(app / "src/iosMain/kotlin/Info.kt", "fun archiveInfo(): String = packerVersion()\n")
    app_swift(app, """        print("zip=\\(InfoKt.archiveInfo())")
        print("OK")""")
    xcode(app)


def s4(out):
    """A transitive upgrade removes a function; the build is silent, the app fails."""
    pub = out / "pub"
    library(pub, "units", "1.0.0", 'package units\n\nfun formatDistance(meters: Int): String = "$meters m"\n')
    library(pub, "units", "2.0.0", 'package units\n\nfun formatLength(meters: Int, suffix: String = "m"): String = "$meters $suffix"\n')
    library(pub, "tripcard", "1.0.0", 'package tripcard\n\nfun tripSummary(): String = "Trip: " + units.formatDistance(1200)\n',
            deps='            api("com.example:units:1.0.0")')
    library(pub, "tripcard", "1.1.0", 'package tripcard\n\nfun tripSummary(): String = "Trip: " + units.formatLength(1200)\n',
            deps='            api("com.example:units:2.0.0")')
    library(pub, "mapview", "3.0.0", 'package mapview\n\nfun mapScale(): String = units.formatLength(50)\n',
            deps='            api("com.example:units:2.0.0")')
    app = out / "s4"
    write(app / "settings.gradle.kts", SETTINGS)
    write(app / "build.gradle.kts", shared_build(True, dependencies='            implementation("com.example:tripcard:1.0.0")\n            implementation("com.example:mapview:3.0.0")'))
    write(app / "src/iosMain/kotlin/Home.kt", "fun homeText(): String = mapview.mapScale() + \" | \" + tripcard.tripSummary()\n")
    app_swift(app, """        let text = HomeKt.homeText()
        print(text)
        print("OK")""")
    xcode(app)


def s5(out):
    """A rebuilt static library is not relinked; the build stays green."""
    app = out / "s5"
    write(app / "settings.gradle.kts", SETTINGS)
    s5_library(app, 100)
    write(app / "src/nativeInterop/cinterop/scale.def", "headers = scale.h\n")
    write(app / "build.gradle.kts", shared_build(False, extra_target="""        compilations.getByName("main").cinterops.create("scale") {
            includeDirs("vendor/scale/include")
        }
        binaries.all { linkerOpts("-L$projectDir/vendor/scale/lib", "-lscale") }
"""))
    write(app / "src/iosMain/kotlin/Price.kt",
          "@file:OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)\n\nimport scale.minor_units\n\nfun cents(): Int = minor_units()\n")
    app_swift(app, """        let value = PriceKt.cents()
        guard value == 100 * 10 else { fatalError("expected 1000 minor units, got \\(value)") }
        print("OK")""")
    xcode(app)


def s5_library(app, value):
    clib(app / "vendor/scale", "scale", "int minor_units(void);\n",
         f'#include "scale.h"\nint minor_units(void) {{ return {value}; }}\n')


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == "update-s5":
        s5_library(out / "s5", 1000)
    else:
        for make in (s1, s2, s3, s4, s5):
            make(out)
        print("fixtures written to", out)
