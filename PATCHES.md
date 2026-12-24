# Changes from upstream

This is the Asciiverse packaging of [Tavern](https://github.com/terra2o/Tavern)
by terra2o, a tavern simulator in C89 and curses (GPL-3.0, `LICENSE`).
Upstream is the `upstream` remote; this build is upstream's `v0.21.3` tag
(2026-12-20). The `asciiverse` branch carries the changes below, one small
commit each, so that updates merge easily. Upstream asks for contributions by
humans only, so nothing here is offered there.

## The game

Rules, prices, events and texts are upstream's, with one exception: when you
call the guards on a thief, people think you're "a coward" (upstream has a
coarser word).

## Code

- **State folder** (`src/compat.c`): the save was in `~/.config/Tavern`, and
  was silently not written when `~/.config` did not exist. It is now in
  `$XDG_STATE_HOME/tavern` (default `~/.local/state/tavern`; on Windows
  without that variable `%LOCALAPPDATA%\tavern`), with every folder made as
  needed. An old save is moved across once.
- **Panels** (`src/ui.c`): below about 115 columns the action list ran over
  into the status panel. It now gets the 56 columns it needs, the log leaves
  the status panel's last rows free on short terminals, and the supplier list
  wraps instead of losing the grape wine price and the favor. Clean from
  100x24 up; wide terminals look as before.
- **Event boxes** (`src/ui.c`): 68 columns instead of 56 or 64, as the text of
  the cat and the brawl ran past the edge and was cut.
- **Clock** (`main.c`): the header showed "-12:00" while an event was open.
- **Windows** (`src/compat.c`, `src/ui.c`): the player's console font is no
  longer shrunk to 8x12 (it stayed so after quitting), and warnings are yellow
  (PDCurses numbers its colors differently, so they came out cyan).
- **Session logging** (`src/log.c`, `main.c`): off unless `LOG_LEVEL` is set,
  then to stderr. `LOG_LEVEL=info tavern 2>tavern.log` mirrors the message log
  with each day's result and the events; `debug` adds every key.

Upstream's to-do names a bug, "Not being able to serve despite not having that
much drinks". What we see is the serving limit: without staff 30 customers a
day, and the log says that more bartenders or waiters are needed.

## Packaging

- Upstream's workflows are removed on this branch: they mirror every push to
  the author's Codeberg and build upstream's own downloads.
- `asciiverse/build.sh` (new): Linux links ncurses statically in Alpine and
  reads the system's terminfo; macOS uses the system's ncurses; Windows is
  crossed on Linux with the PDCurses in `vendor/`, for x86-64 (upstream builds
  32-bit) and ARM64.
- `.github/workflows/asciiverse-release.yml` (new): av archives for all six
  targets plus SHA256SUMS, on a `*-av.*` tag.
- `.github/workflows/asciiverse-smoke.yml`, `asciiverse/smoke-local.py` (new):
  hub's smoke test on six machines against this repo's own release, for the
  time before the title is in the public catalog.
- `asciiverse/record-preview.sh`, `asciiverse/drive.py` (new): the catalog
  preview.
- `asciiverse/tavern.toml`, `asciiverse/tavern.md`, `asciiverse/tavern.cast`
  (new): the catalog manifest, store page and preview.
- `CLAUDE.md`, `PATCHES.md` (new): notes.
