#!/bin/sh
# Records the 100x30 catalog preview, asciiverse/tavern.cast
# (hub/RECORDING.md): the first days of a new tavern, run by
# asciiverse/drive.py. asciinema records a tmux pane (own socket, no status
# line, no user config) that drive.py reads and plays into. The town is
# random, so take the best of a few. Needs asciinema 3 and tmux.
#   asciiverse/record-preview.sh bin/tavern [out.cast]
set -eu
binary=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
out=${2:-$here/tavern.cast}
home=$(mktemp -d)
sock=avrec$$
trap 'tmux -L $sock kill-server 2>/dev/null; rm -rf "$home"' EXIT
mkdir "$home/bin" && cp "$binary" "$home/bin/tavern"
cd "$home"  # nothing in the recording names a local path
export HOME="$home" XDG_STATE_HOME="$home/state" PATH="$home/bin:$PATH" \
  USER=player LOGNAME=player TERM=xterm-256color COLORTERM=truecolor LANG=C.UTF-8
tmux -L "$sock" -f /dev/null new-session -d -s rec -x 100 -y 30 "tavern" \; set -g status off
python3 -I "$here/drive.py" "$sock" rec 52 &
drive=$!
asciinema rec --headless --overwrite -q --window-size 100x30 --idle-time-limit 2 \
  --capture-env "TERM,COLORTERM,LANG" --title "Tavern" \
  --command "tmux -L $sock attach -t rec" "$out"
wait "$drive"
