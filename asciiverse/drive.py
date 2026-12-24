"""Runs the tavern for the catalog preview (asciiverse/record-preview.sh).

    python3 -I drive.py <tmux socket> <session> [seconds] [pace]

Reads the tmux pane and keeps shop: orders drink when it runs low, hires,
advertises, cleans the path, picks fruit in the orchard and answers whatever
the evening brings. Quits (Q) when the time is up.
"""
import re
import subprocess
import sys
import time

SOCK, SESS = sys.argv[1:3]
LENGTH = float(sys.argv[3]) if len(sys.argv) > 3 else 55
PACE = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
T0 = time.time()


def tmux(*args):
    return subprocess.run(["tmux", "-L", SOCK, *args], capture_output=True,
                          text=True).stdout


def screen():
    return tmux("capture-pane", "-p", "-t", SESS)


def key(k, wait=0.6):
    tmux("send-keys", "-t", SESS, k)
    time.sleep(max(wait * PACE, 0.06))


def number(k, value):
    key(k, 0.8)
    for digit in str(value):
        key(digit, 0.15)
    key("Enter", 1.0)


def orchard():
    """Walk to each fruit as it falls; leave after five."""
    since, picked = time.time(), 0
    while "COLLECT FRUITS" in (text := screen()):
        rows = text.split("\n")
        top = next(i for i, r in enumerate(rows) if "COLLECT FRUITS" in r)
        left = rows[top].index("COLLECT") - 2
        right = len(rows[top].rstrip()) - 1
        inside = [r[left + 1:right] for r in rows[top + 1:]]
        cells = {}
        for y, r in enumerate(inside):
            if r.strip().startswith(("qqq", "───")) or not r:
                break
            for x, c in enumerate(r):
                if c in "@AG":
                    cells.setdefault(c, []).append((x, y))
        if "@" not in cells:
            break
        x, y = cells["@"][0]
        fruit = cells.get("A", []) + cells.get("G", [])
        if time.time() - since > 14 * PACE:
            key("Escape", 0.5)
            break
        if not fruit:
            time.sleep(0.05)
            continue
        fx, fy = min(fruit, key=lambda f: abs(f[0] - x) + abs(f[1] - y))
        key("Right" if fx > x else "Left" if fx < x else "Down" if fy > y else "Up", 0.03)


turn = 0
while time.time() - T0 < LENGTH:
    text = screen()
    if not text.strip():
        break
    def stat(pattern, default=0.0):
        m = re.search(pattern, text)
        return float(m[1]) if m else default
    if "!!" in text and re.search(r"[1-3] ?[-.] ", text):
        time.sleep(1.8 * PACE)     # an evening visitor: read, then decide
        if "DRUNK CAT" in text or "PUKED" in text or "SOLDIERS DEMAND" in text or "REFUGEES" in text:
            key("1", 1.2)
        elif "BRAWL" in text:
            key("2", 1.2)
        else:
            key("1", 1.2)
        continue
    if "ACTIONS" not in text:
        key("Escape", 0.3)
        continue
    money, ale = stat(r"Money: \$(-?[\d.]+)"), stat(r"Ale: (-?\d+) mugs")
    dirt, day = stat(r"Pathway dirt: (\d+)"), stat(r"DAY (\d+)")
    turn += 1
    if turn == 1:
        number("7", 40)            # ale at the merchant's price
        number("W", "7.50")        # and not sold at the same
    elif turn == 2:
        number("5", 100)
    elif turn == 3:
        key("9", 0.5)
        orchard()
    elif turn == 4:
        key("s", 2.0), key("Down", 0.8), key("Enter", 0.8), key("Escape", 0.4)
        key("d", 2.0), key("Escape", 0.4)
        key("B", 0.8)
    elif ale < 25 and money > 160:
        number("7", int(min(money * 0.5 / 5, 60)))
    elif dirt >= 4:
        key("6", 0.8)
    elif money > 450 and "Employees: 0/" in text:
        key("P", 1.0), key("1", 1.0)
    elif turn % 4 == 0:
        number("5", 60)
    else:
        key("1" if turn % 2 else "2", 0.8)
key("Q", 1.0)
if tmux("list-sessions").strip():
    print("still running after Q", file=sys.stderr)
    print(screen(), file=sys.stderr)
    tmux("kill-session", "-t", SESS)
