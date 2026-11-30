#!/usr/bin/env bash
# Full release checklist: private/RELEASING.md (local only, not in git).
# Tag the current commit as v<version>, where <version> is __version__ in
# src/csd_blackjack/__init__.py. Does not push; run `git push origin <tag>`.
set -e
cd "$(dirname "${BASH_SOURCE[0]}")/.."
python3 packaging/version.py check
TAG="$(python3 packaging/version.py tag)"
[ -z "$(git status --porcelain)" ] || { echo "working tree is not clean"; exit 1; }
git tag -a "$TAG" -m "CSD Blackjack $TAG"
echo "Created tag $TAG (push with: git push origin $TAG)"
