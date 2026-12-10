#!/usr/bin/env bash
# Build the .rpm around dist/<name> (run PyInstaller first).
# The same script is used by every CSD app: it takes the app name from the
# csd-<app>.spec file next to it. Needs rpmbuild ("sudo apt install rpm" on Debian/Ubuntu).
# Result: packaging/linux/rpm/build/<name>-<version>-1.<dist>.x86_64.rpm
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"

specs=("$HERE"/csd-*.spec)
[ ${#specs[@]} -eq 1 ] && [ -f "${specs[0]}" ] || { echo "expected exactly one csd-*.spec in $HERE" >&2; exit 1; }
SPEC="${specs[0]}"
NAME="$(basename "$SPEC" .spec)"       # csd-blackbox
APPID="${NAME#csd-}"                   # blackbox

command -v rpmbuild >/dev/null || {
    echo "rpmbuild is required to build the RPM (install the rpm package)" >&2
    exit 1
}
VERSION="$(python3 "$ROOT/packaging/version.py")"
python3 "$ROOT/packaging/version.py" check

rm -rf "$HERE/build"
TOPDIR="$HERE/build/rpmbuild"
mkdir -p "$TOPDIR"/{BUILD,BUILDROOT,RPMS,SOURCES,SPECS,SRPMS}
cp "$ROOT/dist/$NAME" \
   "$ROOT/packaging/linux/ca.csd.$APPID.desktop" \
   "$ROOT/packaging/linux/ca.csd.$APPID.metainfo.xml" \
   "$ROOT/packaging/linux/icons/ca.csd.$APPID.png" \
   "$ROOT/LICENSE" "$TOPDIR/SOURCES/"

rpmbuild -bb \
    --define "_topdir $TOPDIR" \
    --define "pkg_version $VERSION" \
    "$SPEC"

cp "$TOPDIR"/RPMS/*/*.rpm "$HERE/build/"
echo "Built: $(ls "$HERE"/build/*.rpm)"
