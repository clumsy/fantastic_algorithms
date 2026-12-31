"""house: the rooms and doors for the word book, one room for all pieces that end in the same places; the way of ook is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

WORD, WAY = "book", "ook"
ends = {}
for i in range(5):
    for j in range(i + 1, 5): ends.setdefault(WORD[i:j], set()).add(j)
rooms = {}
for p, e in sorted(ends.items(), key=lambda x: -len(x[0])): rooms.setdefault(frozenset(e), []).append(p)
home = {p: r[0] for r in rooms.values() for p in r}; home[""] = ""
doors = {(home[p[:-1]], p[-1], home[p]) for p in ends}
assert len(ends) == 9 and len(rooms) == 5 and len(doors) == 8
AT = {"": (52, 130, 84), "b": (176, 52, 44), "bo": (274, 52, 48), "boo": (386, 52, 76), "o": (228, 176, 44), "book": (478, 176, 62)}
TEXT = {r[0]: r for r in rooms.values()}; TEXT[""] = ["entrance"]
s = SVG(520, 262)
way = {(home[WAY[:k]], WAY[k], home[WAY[:k + 1]]) for k in range(len(WAY))}
h = lambda n: 23 * len(TEXT[n]) / 2 + 9 if n == "book" else 19
for a, c, b in sorted(doors):
    (x1, y1, w1), (x2, y2, w2) = AT[a], AT[b]; on = (a, c, b) in way; col = "darkorange" if on else "#777777"; sw = 3 if on else 1.5
    if a == "" and b == "book": s.path(f"M52,150 C70,282 380,272 {x2 - w2 / 2 - 3},{y2 + 34}", color=col, sw=sw); x, y = 250, 244
    elif y1 == y2: s.line(x1 + w1 / 2 + 1, y1, x2 - w2 / 2 - 2, y2, color=col, sw=sw); x, y = (x1 + w1 / 2 + x2 - w2 / 2) / 2, y1 - 9
    else:
        dx, dy = x2 - x1, y2 - y1; f = lambda w, hh: min((w / 2 + 2) / abs(dx), (hh + 2) / abs(dy)); u, v = f(w1, h(a)), f(w2, h(b))
        s.line(x1 + dx * u, y1 + dy * u, x2 - dx * v, y2 - dy * v, color=col, sw=sw); m = (u + 1 - v) / 2; x, y = x1 + dx * m, y1 + dy * m + 6; s.circle(x, y - 6, 11, stroke="none", fill="white")
    s.text(x, y, Plain(c), size=19, color="darkorange" if on else "black")
for n, (x, y, w) in AT.items():
    on = any(n in (a, b) for a, _, b in way); s.rect(x - w / 2, y - h(n), w, 2 * h(n), stroke="darkorange" if on else "black", fill="#fff4ef" if on else "white", sw=2.2 if on else 1.5)
    if n == "book": [s.text(x, y - h(n) + 25 + 23 * k, Plain(t), size=18) for k, t in enumerate(TEXT[n])]
    else: s.text(x, y + 6, Plain(", ".join(TEXT[n])), size=18, italic=n == "")
s.save("img/house.svg")
