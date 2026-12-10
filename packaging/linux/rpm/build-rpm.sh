#!/usr/bin/env bash
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
VERSION="$(python3 "$ROOT/packaging/version.py")"
python3 "$ROOT/packaging/version.py" check

command -v rpmbuild >/dev/null || {
    echo "rpmbuild is required to build the RPM (install the rpm package)" >&2
    exit 1
}

TOPDIR="$HERE/build/rpmbuild"
mkdir -p "$TOPDIR"/{BUILD,BUILDROOT,RPMS,SOURCES,SPECS,SRPMS}
cp "$ROOT/dist/csd-blackjack" "$TOPDIR/SOURCES/"
cp "$ROOT/packaging/linux/ca.csd.blackjack.desktop" "$TOPDIR/SOURCES/"
cp "$ROOT/packaging/linux/ca.csd.blackjack.metainfo.xml" "$TOPDIR/SOURCES/"
cp "$ROOT/packaging/linux/icons/ca.csd.blackjack.png" "$TOPDIR/SOURCES/"
cp "$ROOT/LICENSE" "$TOPDIR/SOURCES/"

rpmbuild -bb \
    --define "_topdir $TOPDIR" \
    --define "pkg_version $VERSION" \
    "$HERE/csd-blackjack.spec"

cp "$TOPDIR"/RPMS/*/*.rpm "$HERE/build/"
echo "Built: packaging/linux/rpm/build/csd-blackjack-$VERSION-1.*.rpm"
