"""Top trading cycles on six agents a..f, each owning the house with its own letter. Left: round 1, everyone
points at the owner of their favourite house; the cycle a -> c -> a and the self-loop e trade (red). Right:
round 2 among b, d, f, pointing at their favourites among the houses left, which forms the cycle b -> d -> f -> b."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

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
s = SVG(520, 250)
for k, (point, cyc) in enumerate(rounds):
    cx, cy, R = 130 + k * 260, 115, 80
    pos = {v: (cx + R * math.cos(-math.pi / 2 + 2 * math.pi * i / 6), cy + R * math.sin(-math.pi / 2 + 2 * math.pi * i / 6)) for i, v in enumerate(names)}
    oncyc = {v for c in cyc for v in c}
    for u, v in point.items():
        col, sw = ("red", 2) if u in oncyc else ("gray", 1.2)
        (x1, y1), (x2, y2) = pos[u], pos[v]
        if u == v:
            dx, dy = (x1 - cx) / R, (y1 - cy) / R
            s.path(f"M{x1 + dx * 14 - dy * 8},{y1 + dy * 14 + dx * 8} C{x1 + dx * 50 - dy * 20},{y1 + dy * 50 + dx * 20} {x1 + dx * 50 + dy * 20},{y1 + dy * 50 - dx * 20} {x1 + dx * 14 + dy * 8},{y1 + dy * 14 - dx * 8}", color=col, sw=sw)
            continue
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        bend = 10
        mx, my = (x1 + x2) / 2 - uy * bend, (y1 + y2) / 2 + ux * bend
        s.path(f"M{x1 + ux * 15},{y1 + uy * 15} Q{mx},{my} {x2 - ux * 16},{y2 - uy * 16}", color=col, sw=sw)
    for v, (x, y) in pos.items():
        gone = k == 1 and v not in point
        s.circle(x, y, 14, stroke="#cccccc" if gone else "black", fill="white", dash=gone)
        s.text(x, y + 5, v, size=14, italic=True, color="#cccccc" if gone else "black")
    s.text(cx, 232, Tex(f"round {k + 1}: " + ", ".join("$" + r" \to ".join(c) + (r" \to " + c[0] + "$" if len(c) > 1 else "$ keeps its own") for c in cyc)), size=12, color="red")
s.save("img/rounds.svg")
