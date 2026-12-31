"""levels: eight people in three rooms. A lamp is on where somebody sits alone; where two have met, it stays off."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
from hashes import hash32

rest, rooms = "Ann Bob Cleo Dan Eve Finn Hal Kim".split(), []
while rest:
    size = -(-3 * len(rest) // 2); at = {}
    for n in rest: at.setdefault(hash32(n, len(rooms) + 1) % size, []).append(n)
    rooms.append((size, at)); rest = [n for n in rest if any(n in v and len(v) > 1 for v in at.values())]
assert [r[0] for r in rooms] == [12, 6, 3] and [v[0] for _, at in rooms for _, v in sorted(at.items()) if len(v) == 1] == "Cleo Bob Hal Dan Ann Finn Kim Eve".split()
C, X0 = 46, 4
s = SVG(X0 * 2 + 12 * C, 290)
for r, (size, at) in enumerate(rooms):
    y = 8 + r * 98
    for k in range(size):
        x, who = X0 + k * C, at.get(k, []); on = len(who) == 1
        s.rect(x + 2, y, C - 4, 38, stroke="darkorange" if len(who) > 1 else "blue" if on else "#aaaaaa", fill="#dde6ff" if on else "white", sw=2.2 if who else 1.2)
        if on: s.circle(x + C / 2, y + 19, 8, stroke="blue", fill="blue")
        for j, n in enumerate(who): s.text(x + C / 2, y + 56 + 18 * j, Plain(n), size=16, color="blue" if on else "darkorange")
s.save("img/levels.svg")
