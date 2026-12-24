# Tavern (Asciiverse packaging)

terra2o's Tavern (C89, curses, GPL-3.0), packaged for the Asciiverse catalog
(id `tavern`, kind `game`, genre `simulation`). Not our code: keep our changes
small and separate, and list every one in PATCHES.md.

- **Upstream wants human contributors only.** No UPSTREAM.md, no issues, no
  pull requests, nothing offered there.
- `upstream` is github.com/terra2o/Tavern (branch `main`, very active); ours is
  branch `asciiverse` (from the `v0.21.3` tag), `origin`
  github.com/theasciiverse/tavern. Never push upstream's tags.
- Build: `make release` (needs ncurses), or `asciiverse/build.sh` as the
  release does. C89: declarations first, no `//` comments.
- Release: tag `v<upstream version>-av.<n>` and push it.
- The save is in `$XDG_STATE_HOME/tavern`. Scripted runs always set a scratch
  `HOME` and `XDG_STATE_HOME` in the same command.
- Preview: `asciiverse/record-preview.sh bin/tavern`.
- Catalog drafts: `asciiverse/tavern.toml` and `.md`, copied to hub.
