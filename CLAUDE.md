# CSD Blackjack

Blackjack card game (pyglet). Part of a family of CSD apps that share one structure and one release process:
`csd-blackjack` (this), `csd-blackbox`, `csd-klondike` (sibling folders in `~/Coding`). Keep them aligned; when you change
packaging or the workflow in one, check the other two.

## Layout

- `src/csd_blackjack/` : the app (`__main__.py`, assets inside the package). `__version__` in `__init__.py` is the ONLY hand-edited version.
- `packaging/version.py` : prints the version / tag, `check` fails unless the newest `<release>` in the metainfo matches.
- `packaging/release.sh` : checks, then makes the `vX.Y.Z` tag (does not push).
- `packaging/pyinstaller/*.spec`, `packaging/windows/*.iss` (Inno Setup; never change `AppId`), `packaging/macos/`, `packaging/linux/` (`.desktop`, metainfo, icons, `deb/`, `rpm/`).
- `.github/workflows/release.yml` : builds Linux, Windows, macOS (Apple silicon + Intel); a `v*` tag also makes a DRAFT release. Manual runs (`workflow_dispatch`) build only.
- `private/` is local only (not in git). `private/RELEASING.md` has the release checklist.

## Rules

- `.gitignore` ignores everything and whitelists on purpose. A new tracked file needs a `!` line.
- Names: package `csd-blackjack`, app id `ca.csd.blackjack`, display name "CSD Blackjack", GitHub repo `Calab/blackjack` (NOT `csd-blackjack`).
- License is GPL-3.0-or-later everywhere (pyproject, metainfo, deb copyright, rpm spec).
- Each release needs a new `<release>` entry at the TOP of `<releases>` in `packaging/linux/ca.csd.blackjack.metainfo.xml`.
- Push the branch before the tag. `git push` does not push tags.
- Linux packages: `.deb` and `.rpm`. The globe button opens the GitHub Releases page.
- The workflow renames the `.deb` and `.rpm` to `csd-blackjack-<ver>-linux-x86_64.*` in all three apps; the README install lines depend on this.
- Builds are unsigned. Do not push, tag or publish without being asked.
- Workflow actions must run on Node 24 (checkout v6, setup-python v6, upload-artifact v6, download-artifact v7).
- Test workflow changes with `gh workflow run release.yml --ref main` before tagging. macOS arm64 runners sometimes never start; re-run.

## Shared RPM build

`packaging/linux/rpm/build-rpm.sh` is byte-identical in blackbox, klondike and blackjack; it takes the app name from the
single `csd-*.spec` beside it. The three specs differ only in Name, Summary, URL and description. If you change the script
or the spec body, change it in all three. Output: `packaging/linux/rpm/build/*.rpm`. The spec uses soname `Requires` (works on
Fedora and openSUSE) and `_build_id_links none` on purpose (every PyInstaller binary shares one bootloader build-id).

## Known differences from the sibling apps

- The `.deb` and `.rpm` ride inside the Linux artifact (blackbox uploads them as separate artifacts).
- The workflow runs `apt-get update` before installing `rpm`; the others do not.
- Needs `pillow` (blackbox does not).
- `.desktop` `StartupWMClass` is `Blackjack`: it must equal the window caption in `__main__.py` (pyglet derives the X11 `WM_CLASS` from it). Change both together.
- `.vscode/` (a debug launch config) is local only.
