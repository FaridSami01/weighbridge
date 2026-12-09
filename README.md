# weighbridge
## Weighbridge PC: automatic updates

The weighbridge PC runs its own copy of the app. Start it with `start_weighbridge.bat`:
it runs `git pull` first, so every restart picks up the latest merged changes.

One-time setup on that PC:
1. Install Git for Windows (https://git-scm.com/download/win).
2. Clone the repo: `git clone https://github.com/FaridSami01/weighbridge.git`
3. Copy the local settings (e.g. `.env` / environment variables, sync scripts) from the old folder into the new one.
4. Point the desktop shortcut / startup entry at `start_weighbridge.bat`.
