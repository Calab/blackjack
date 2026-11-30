#!/usr/bin/env python3
"""Single source of truth for the release version.

The version lives in src/csd_blackjack/__init__.py (__version__). Usage:

    python3 packaging/version.py          print the version, e.g. 1.0.0
    python3 packaging/version.py tag      print the git tag name, e.g. v1.0.0
    python3 packaging/version.py check    fail unless the newest <release> in
                                          the AppStream metainfo matches
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INIT = ROOT / "src" / "csd_blackjack" / "__init__.py"
METAINFO = ROOT / "packaging" / "linux" / "ca.csd.blackjack.metainfo.xml"


def version():
    m = re.search(r'^__version__ = "(.+)"', INIT.read_text(), re.M)
    if not m:
        sys.exit(f"no __version__ found in {INIT}")
    return m.group(1)


def check():
    v = version()
    m = re.search(r'<release\s+version="([^"]+)"', METAINFO.read_text())
    if not m or m.group(1) != v:
        sys.exit(f"version mismatch: __version__ is {v} but the newest release "
                 f"in {METAINFO.name} is {m.group(1) if m else 'missing'}; "
                 f"add a <release> entry for {v}")
    print(f"version {v} OK")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "":
        print(version())
    elif cmd == "tag":
        print(f"v{version()}")
    elif cmd == "check":
        check()
    else:
        sys.exit(__doc__)
