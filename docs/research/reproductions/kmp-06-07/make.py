"""Generate the KMP-07 and KMP-06 reproduction fixtures. Usage: python3 make.py <output-dir>"""
import pathlib
import sys

KOTLIN = "2.4.21"
SQLDELIGHT = "2.4.1"

SETTINGS = """pluginManagement {
    repositories { gradlePluginPortal(); mavenCentral(); google() }
}
dependencyResolutionManagement {
    repositories { mavenCentral(); google() }
}
rootProject.name = "%s"
%s"""


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def module(name, framework, extra_plugins="", extra=""):
    return f"""@file:OptIn(org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeCacheApi::class)

import org.jetbrains.kotlin.gradle.plugin.mpp.DisableCacheInKotlinVersion

plugins {{
    kotlin("multiplatform"){extra_plugins}
}}

val staticFramework = (findProperty("staticFramework") as String?)?.toBoolean() ?: true

kotlin {{
    iosX64 {{
        binaries.framework {{
            baseName = "{framework}"
            isStatic = staticFramework
            if (findProperty("noCache") == "true") {{
                disableNativeCache(version = DisableCacheInKotlinVersion.`2_4_21`, reason = "KT-42254 experiment")
            }}
        }}
    }}
{extra}}}
"""


def xcodeproj(root, frameworks, gradle_prefixes, app_dir="iosApp"):
    """A minimal app target. Each framework gets its own direct-integration script phase."""
    ids = iter(f"AA{n:022X}" for n in range(1, 200))
    project, group, src, buildfile, product, target = (next(ids) for _ in range(6))
    sources, proj_list, tgt_list = (next(ids) for _ in range(3))
    pd, pr, td, tr = (next(ids) for _ in range(4))
    phases, script_objs = [], []
    for framework, prefix in zip(frameworks, gradle_prefixes):
        pid = next(ids)
        phases.append(pid)
        script = f'cd \\"$SRCROOT/..\\" && \\"$GRADLE_BIN\\" $GRADLE_FLAGS $EXTRA_GRADLE_FLAGS {prefix}:embedAndSignAppleFrameworkForXcode'
        script_objs.append(
            f'{pid} = {{isa = PBXShellScriptBuildPhase; name = "Compile {framework}"; shellPath = /bin/sh; '
            f'shellScript = "{script}\\n"; alwaysOutOfDate = 1; }};'
        )
    search = " ".join(
        f'"$(SRCROOT)/../{(p.strip(":") + "/") if p else ""}build/xcode-frameworks/$(CONFIGURATION)/$(SDK_NAME)",'
        for p in gradle_prefixes
    )
    ldflags = '"$(inherited)", ' + " ".join(f'"-framework", {f},' for f in frameworks)
    common = "SDKROOT = iphoneos; IPHONEOS_DEPLOYMENT_TARGET = 16.0; SWIFT_VERSION = 5.0; ENABLE_USER_SCRIPT_SANDBOXING = NO;"
    tsettings = (
        f'PRODUCT_NAME = App; PRODUCT_BUNDLE_IDENTIFIER = dev.repro.app; GENERATE_INFOPLIST_FILE = YES; '
        f'INFOPLIST_KEY_UILaunchScreen_Generation = YES; CODE_SIGNING_ALLOWED = NO; LD_RUNPATH_SEARCH_PATHS = ("$(inherited)", "@executable_path/Frameworks"); '
        f'FRAMEWORK_SEARCH_PATHS = ("$(inherited)", {search}); OTHER_LDFLAGS = ({ldflags});'
    )
    pbx = f"""// !$*UTF8*$!
{{ archiveVersion = 1; classes = {{}}; objectVersion = 56; objects = {{
{project} = {{isa = PBXProject; buildConfigurationList = {proj_list}; compatibilityVersion = "Xcode 14.0"; mainGroup = {group}; productRefGroup = {group}; projectDirPath = ""; projectRoot = ""; targets = ({target}); }};
{group} = {{isa = PBXGroup; children = ({src}, {product}); sourceTree = "<group>"; }};
{src} = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = App.swift; sourceTree = "<group>"; }};
{product} = {{isa = PBXFileReference; explicitFileType = wrapper.application; path = App.app; sourceTree = BUILT_PRODUCTS_DIR; }};
{buildfile} = {{isa = PBXBuildFile; fileRef = {src}; }};
{sources} = {{isa = PBXSourcesBuildPhase; files = ({buildfile}); }};
{" ".join(script_objs)}
{target} = {{isa = PBXNativeTarget; name = App; productName = App; productReference = {product}; productType = "com.apple.product-type.application"; buildConfigurationList = {tgt_list}; buildPhases = ({", ".join(phases)}, {sources}); buildRules = (); dependencies = (); }};
{proj_list} = {{isa = XCConfigurationList; buildConfigurations = ({pd}, {pr}); defaultConfigurationName = Debug; }};
{tgt_list} = {{isa = XCConfigurationList; buildConfigurations = ({td}, {tr}); defaultConfigurationName = Debug; }};
{pd} = {{isa = XCBuildConfiguration; name = Debug; buildSettings = {{{common} ONLY_ACTIVE_ARCH = YES; SWIFT_OPTIMIZATION_LEVEL = "-Onone"; }}; }};
{pr} = {{isa = XCBuildConfiguration; name = Release; buildSettings = {{{common}}}; }};
{td} = {{isa = XCBuildConfiguration; name = Debug; buildSettings = {{{tsettings}}}; }};
{tr} = {{isa = XCBuildConfiguration; name = Release; buildSettings = {{{tsettings}}}; }};
}}; rootObject = {project}; }}
"""
    write(root / app_dir / "App.xcodeproj/project.pbxproj", pbx)


def kmp07(root):
    write(root / "settings.gradle.kts", SETTINGS % ("kmp07", ""))
    build = module(
        "kmp07",
        "Shared",
        extra_plugins=f' version "{KOTLIN}"\n    id("app.cash.sqldelight") version "{SQLDELIGHT}"',
        extra=f"""    sourceSets {{
        iosMain.dependencies {{ implementation("app.cash.sqldelight:native-driver:{SQLDELIGHT}") }}
    }}
""",
    )
    build += '\nsqldelight {\n    databases { create("Db") { packageName.set("repro.db") } }\n}\n'
    write(root / "build.gradle.kts", build)
    write(root / "src/commonMain/sqldelight/repro/db/Note.sq", "CREATE TABLE note (body TEXT NOT NULL);\n\ncount:\nSELECT count(*) FROM note;\n")
    write(
        root / "src/iosMain/kotlin/Repro.kt",
        """import app.cash.sqldelight.driver.native.NativeSqliteDriver
import repro.db.Db

fun noteCount(): Long {
    val driver = NativeSqliteDriver(Db.Schema, "repro.db")
    return Db(driver).noteQueries.count().executeAsOne()
}
""",
    )
    write(
        root / "iosApp/App.swift",
        """import Shared

@main
struct Main {
    static func main() {
        print("noteCount=\\(ReproKt.noteCount())")
    }
}
""",
    )
    xcodeproj(root, ["Shared"], [""])


def kmp06(root):
    write(root / "settings.gradle.kts", SETTINGS % ("kmp06", 'include(":first", ":second", ":umbrella")\n'))
    write(root / "build.gradle.kts", f'plugins {{\n    kotlin("multiplatform") version "{KOTLIN}" apply false\n}}\n')
    for name, framework in (("first", "First"), ("second", "Second")):
        write(root / name / "build.gradle.kts", module(name, framework))
        write(root / name / f"src/iosMain/kotlin/{framework}.kt", f'fun {name}Greeting(): String = "hello from {framework}"\n')
    write(
        root / "iosApp/App.swift",
        """import First
import Second

@main
struct Main {
    static func main() {
        print(FirstKt.firstGreeting())
        print(SecondKt.secondGreeting())
    }
}
""",
    )
    xcodeproj(root, ["First", "Second"], [":first", ":second"])

    # Remedy from KT-42254: one umbrella framework exporting both modules.
    write(
        root / "umbrella/build.gradle.kts",
        """plugins {
    kotlin("multiplatform")
}

kotlin {
    iosX64 {
        binaries.framework {
            baseName = "Umbrella"
            isStatic = true
            export(project(":first"))
            export(project(":second"))
        }
    }
    sourceSets {
        iosMain.dependencies {
            api(project(":first"))
            api(project(":second"))
        }
    }
}
""",
    )
    write(root / "umbrella/src/iosMain/kotlin/Umbrella.kt", "internal const val UMBRELLA = true\n")
    write(root / "iosAppUmbrella/App.swift", (root / "iosApp/App.swift").read_text().replace("import First\nimport Second", "import Umbrella"))
    xcodeproj(root, ["Umbrella"], [":umbrella"], app_dir="iosAppUmbrella")


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    kmp07(out / "kmp07")
    kmp06(out / "kmp06")
    print("fixtures written to", out)
