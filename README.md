This is a game that was created using Claude AI.

A blackjack card game with splitting, doubling down and insurance, several card designs and card backs.

## Installation

Download the file for your system from the Releases page.

**Windows:** run `csd-blackjack-<version>-windows-x86_64-setup.exe`. It installs for your user account by default and adds a
Start Menu entry. If you prefer not to install, `csd-blackjack-<version>-windows-x86_64.exe` is a portable copy you can run from anywhere.
The downloads are not yet code-signed, so Windows SmartScreen may say "Windows protected your PC". Choose "More info", then "Run anyway".

**macOS:** download the `.dmg` that matches your Mac (`apple-silicon` for M1 and later, `intel` for older Macs), open it and drag
CSD Blackjack to Applications. The app is not yet signed or notarized, so the first time, right-click (or Control-click) the app
and choose Open, then confirm. You may need to do this from Applications rather than from inside the disk image.

**Linux:** install the `.deb` with `sudo apt install ./csd-blackjack_<version>_amd64.deb`, the `.rpm` with
`sudo dnf install ./csd-blackjack-<version>-1.x86_64.rpm`, or the `.snap` with
`sudo snap install --dangerous csd-blackjack_<version>_amd64.snap`. There is also a single-file
`csd-blackjack-<version>-linux-x86_64` binary: make it executable with `chmod +x` and run it.

## Run from source

Requires Python 3.11 to 3.13:

    pip install .
    csd-blackjack            # or: python -m csd_blackjack

Licensed under the GNU General Public License, version 3 or later (see LICENSE).
