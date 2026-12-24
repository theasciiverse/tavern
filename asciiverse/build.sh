#!/bin/sh
# Builds Tavern for the Asciiverse catalog into bin/tavern (tavern.exe).
#   Linux:   docker run --rm -v "$PWD":/src -w /src alpine:3.22 sh asciiverse/build.sh
#            (static against Alpine's ncurses; reads the system's terminfo)
#   macOS:   sh asciiverse/build.sh           (the system's ncurses)
#   Windows: sh asciiverse/build.sh x86_64-w64-mingw32    (or aarch64-, from
#            Linux: MinGW-w64 or llvm-mingw, with the vendored PDCurses)
set -eu
if [ -f /etc/alpine-release ]; then
  apk add --no-cache build-base ncurses-dev ncurses-static >/dev/null
fi
make clean >/dev/null
if [ $# -gt 0 ]; then
  make clean-windows >/dev/null
  # -static in the compiler name reaches the one link the Makefile does
  make windows CC_WIN="$1-gcc" AR_WIN="$1-ar" STRIP_WIN="$1-strip" WINDRES_WIN="$1-windres" \
    LIBS_WIN="vendor/pdcurses/wincon/pdcurses.a -lm -static -s"
  exit
fi
if [ -f /etc/alpine-release ]; then
  make release LIBS="-static -lncursesw -lm"
else
  make release
fi
strip bin/tavern
