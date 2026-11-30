#!/usr/bin/env bash
set -e
APP_NAME="blackjack"
PKG_NAME="csd-$APP_NAME"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"
VERSION="$(python3 ../../version.py)"
python3 ../../version.py check
ARCH="amd64"
PKG_DIR="build/${PKG_NAME}_${VERSION}_${ARCH}"

# Clean any previous staging directory
rm -rf build

# 1. Create standard Linux target directories inside staging
mkdir -p "$PKG_DIR/DEBIAN"
mkdir -p "$PKG_DIR/usr/bin"
mkdir -p "$PKG_DIR/usr/share/applications"
mkdir -p "$PKG_DIR/usr/share/metainfo"
mkdir -p "$PKG_DIR/usr/share/doc/$PKG_NAME"

# 2. Copy dpkg control & copyright files
sed "s/@VERSION@/$VERSION/" control > "$PKG_DIR/DEBIAN/control"
cp copyright "$PKG_DIR/usr/share/doc/$PKG_NAME/copyright"

# 3. Copy PyInstaller binary & desktop metadata
cp "../../../dist/$PKG_NAME" "$PKG_DIR/usr/bin/$PKG_NAME"
cp ../ca.csd.${APP_NAME}.desktop "$PKG_DIR/usr/share/applications/"
cp ../ca.csd.${APP_NAME}.metainfo.xml "$PKG_DIR/usr/share/metainfo/"

# 4. Copy icon (supports SVG and/or 256x256 PNG)
if [ -f "../icons/ca.csd.${APP_NAME}.svg" ]; then
    mkdir -p "$PKG_DIR/usr/share/icons/hicolor/scalable/apps"
    cp ../icons/ca.csd.${APP_NAME}.svg "$PKG_DIR/usr/share/icons/hicolor/scalable/apps/"
fi
if [ -f "../icons/ca.csd.${APP_NAME}.png" ]; then
    mkdir -p "$PKG_DIR/usr/share/icons/hicolor/256x256/apps"
    cp ../icons/ca.csd.${APP_NAME}.png "$PKG_DIR/usr/share/icons/hicolor/256x256/apps/"
fi

# 5. Set required permissions and build the .deb
chmod 755 "$PKG_DIR/usr/bin/$PKG_NAME"
dpkg-deb --root-owner-group --build "$PKG_DIR"

echo "Built: packaging/linux/deb/${PKG_DIR}.deb"
