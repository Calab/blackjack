# -*- mode: python ; coding: utf-8 -*-
import re
import sys
from pathlib import Path

# Resolve paths relative to this .spec file (packaging/pyinstaller/)
SPEC_DIR = Path(SPECPATH).resolve()
ROOT_DIR = SPEC_DIR.parents[1]

PACKAGE_DIR = ROOT_DIR / "src" / "csd_blackjack"
ENTRY_SCRIPT = str(PACKAGE_DIR / "__main__.py")
ASSETS_DIR = str(PACKAGE_DIR / "assets")

# The version comes from the single source of truth, the package itself
VERSION = re.search(r'^__version__ = "(.+)"', (PACKAGE_DIR / "__init__.py").read_text(), re.M).group(1)

# Pick the native executable icon based on the build OS
if sys.platform == "win32":
    APP_ICON = str(ROOT_DIR / "packaging" / "windows" / "app.ico")
elif sys.platform == "darwin":
    APP_ICON = str(ROOT_DIR / "packaging" / "macos" / "AppIcon.icns")
else:
    # Linux ELF binaries don't embed icons; the .desktop file provides it
    APP_ICON = None

a = Analysis(
    [ENTRY_SCRIPT],
    pathex=[str(ROOT_DIR / "src")],
    binaries=[],
    # Bundle the entire 'assets/' folder into 'assets/' inside the binary
    datas=[(ASSETS_DIR, "assets")],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="csd-blackjack",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,             # Keep False: UPX often triggers false-positive antivirus flags
    console=False,         # Equivalent to --windowed (hides background terminal)
    icon=APP_ICON,
)

# On macOS, wrap the executable into a proper .app bundle
if sys.platform == "darwin":
    app = BUNDLE(
        exe,
        name="CSD Blackjack.app",
        icon=APP_ICON,
        bundle_identifier="ca.csd.blackjack",
        version=VERSION,
    )
