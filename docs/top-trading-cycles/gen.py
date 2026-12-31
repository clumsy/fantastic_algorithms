"""Six friends and their rooms, a to f. Left: in round 1 everybody points at the owner of the room they want most; Ann
and Cleo swap and Eve keeps hers (red). Right: in round 2 Bob, Dan and Finn point at the best room left, a ring."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

names = "abcdef"
P = {"a": "cbad ef", "b": "adcbef", "c": "afcbde", "d": "cfebda", "e": "eabcdf", "f": "abcedf"}
P = {k: v.replace(" ", "") for k, v in P.items()}


def ttc():
    alive, rounds = set(names), []
    while alive:
        point = {i: next(h for h in P[i] if h in alive) for i in sorted(alive)}
        cyc, seen = [], set()
        for s in sorted(alive):
            path, x = [], s
            while x not in path and x not in seen: path.append(x); x = point[x]
            if x in path: cyc.append(path[path.index(x):])
            seen |= set(path)
        rounds.append((point, cyc))
        for c in cyc: alive -= set(c)
    return rounds


rounds = ttc()
assert [sorted(map(sorted, c)) for _, c in rounds] == [[["a", "c"], ["e"]], [["b", "d", "f"]]]
N = {"a": "Ann", "b": "Bob", "c": "Cleo", "d": "Dan", "e": "Eve", "f": "Finn"}
s = SVG(660, 330)
for k, (point, cyc) in enumerate(rounds):
    cx, cy, R = 165 + k * 330, 145, 108
    pos = {v: (cx + R * math.cos(-math.pi / 2 + 2 * math.pi * i / 6), cy + R * math.sin(-math.pi / 2 + 2 * math.pi * i / 6)) for i, v in enumerate(names)}
    oncyc = {v for c in cyc for v in c}
    for u, v in point.items():
        col, sw = ("red", 2) if u in oncyc else ("gray", 1.2)
        (x1, y1), (x2, y2) = pos[u], pos[v]
        if u == v:
            dx, dy = (x1 - cx) / R, (y1 - cy) / R
            s.path(f"M{x1 + dx * 22 - dy * 10},{y1 + dy * 22 + dx * 10} C{x1 + dx * 62 - dy * 26},{y1 + dy * 62 + dx * 26} {x1 + dx * 62 + dy * 26},{y1 + dy * 62 - dx * 26} {x1 + dx * 23 + dy * 10},{y1 + dy * 23 - dx * 10}", color=col, sw=sw)
            continue
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        bend = 14
        mx, my = (x1 + x2) / 2 - uy * bend, (y1 + y2) / 2 + ux * bend
        s.path(f"M{x1 + ux * 24},{y1 + uy * 24} Q{mx},{my} {x2 - ux * 25},{y2 - uy * 25}", color=col, sw=sw)
    for v, (x, y) in pos.items():
        gone = k == 1 and v not in point
        s.circle(x, y, 23, stroke="#cccccc" if gone else "black", fill="white", dash=gone)
        s.text(x, y + 6, N[v], size=17, color="#cccccc" if gone else "black")
    s.text(cx, 318, Plain(["round 1: two swap, Eve stays", "round 2: Bob, Dan and Finn"][k]), size=18, color="red")
s.save("img/rounds.svg")
