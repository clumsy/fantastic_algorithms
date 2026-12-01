import sys
sys.path.insert(0, "../tools")
from svg import SVG
import hrw

SERVERS = list("ABCD")
KEYS = ["alice", "carol", "dave", "frank", "judy"]


def score_table(fname, removed=None):
    CW, RH, X0, Y0 = 70, 30, 90, 34
    s = SVG(X0 + CW * len(SERVERS) + 90, Y0 + RH * len(KEYS) + 16)
    live = [x for x in SERVERS if x != removed]
    for j, srv in enumerate(SERVERS):
        s.text(X0 + j * CW + CW / 2, Y0 - 12, srv, color="gray" if srv == removed else "black", size=15)
    s.text(X0 + CW * len(SERVERS) + 45, Y0 - 12, "owner", italic=True, size=14)
    for i, key in enumerate(KEYS):
        y = Y0 + i * RH
        s.text(X0 - 12, y + RH / 2 + 5, key, anchor="end", italic=True)
        before = hrw.owner(key, SERVERS)
        win = hrw.owner(key, live)
        moved = win != before
        for j, srv in enumerate(SERVERS):
            x = X0 + j * CW
            sc = hrw.score(key, srv)
            if srv == removed:
                col = "gray"
            elif srv == win:
                col = "blue" if moved else "red"
            else:
                col = "black"
            if srv == win:
                s.rect(x + 12, y + 4, CW - 24, RH - 8, stroke=col, sw=2)
            s.text(x + CW / 2, y + RH / 2 + 5, f"{sc:.2f}", color=col)
            if srv == removed:
                s.line(x + 14, y + RH / 2, x + CW - 14, y + RH / 2, color="gray", arrow=False)
        s.text(X0 + CW * len(SERVERS) + 45, y + RH / 2 + 5, win, color="blue" if moved else "black", size=15)
    s.line(X0, Y0 - 4, X0 + CW * len(SERVERS), Y0 - 4, arrow=False)
    s.save(fname)


score_table("img/scores.svg")
score_table("img/remove.svg", removed="C")

# assignment grid: mod n vs HRW, before and after removing C
NAMES = "alice bob carol dave erin frank grace heidi ivan judy mallory niaj olivia peggy rupert sybil".split()
after = [x for x in SERVERS if x != "C"]
rows = [
    ("hash mod 4", [SERVERS[hrw.hash32(k) % 4] for k in NAMES]),
    ("hash mod 3", [after[hrw.hash32(k) % 3] for k in NAMES]),
    ("HRW, A–D", [hrw.owner(k, SERVERS) for k in NAMES]),
    ("HRW, no C", [hrw.owner(k, after) for k in NAMES]),
]
CW, RH, X0, Y0 = 34, 28, 110, 64
s = SVG(X0 + CW * len(NAMES) + 20, Y0 + RH * 4 + 40)
for j, k in enumerate(NAMES):
    x, y = X0 + j * CW + CW / 2, Y0 - 10
    s.parts.append(f'<text x="{x}" y="{y}" text-anchor="start" font-family="Times,serif" font-size="12" '
                   f'font-style="italic" transform="rotate(-45 {x} {y})">{k}</text>')
moved_counts = []
for r, (label, owners) in enumerate(rows):
    y = Y0 + r * RH + (12 if r >= 2 else 0)
    s.text(X0 - 10, y + RH / 2 + 5, label, anchor="end", size=13)
    prev = rows[r - 1][1] if r % 2 == 1 else None
    moved = 0
    for j, o in enumerate(owners):
        changed = prev is not None and prev[j] != o
        moved += changed
        col = "red" if changed else "black"
        s.rect(X0 + j * CW, y, CW, RH, stroke=col, sw=2 if changed else 1, fill="white")
        s.text(X0 + j * CW + CW / 2, y + RH / 2 + 5, o, color=col)
    if prev is not None:
        moved_counts.append(moved)
s.save("img/grid.svg")
print("moved of 16: mod", moved_counts[0], "hrw", moved_counts[1])
