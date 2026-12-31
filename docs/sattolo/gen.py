"""cycles: who gives a present to whom, after ordinary shuffling (several loops) and after the other way (one round)."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

WHO = ["Ann", "Bob", "Cleo", "Dan", "Eve", "Finn"]


def draw_lots(own, rng):
    a = list(range(6))
    for i in range(5, 0, -1): j = rng.randrange(i + 1 if own else i); a[i], a[j] = a[j], a[i]
    return a


def rounds(a):
    left, out = set(range(6)), []
    while left:
        x = min(left); r = [x]; left.remove(x)
        while a[x] in left: x = a[x]; r.append(x); left.remove(x)
        out.append(r)
    return out


seed = next(k for k in range(1000) if sorted(map(len, rounds(draw_lots(True, random.Random(k))))) == [1, 2, 3])
L, R_ = rounds(draw_lots(True, random.Random(seed))), rounds(draw_lots(False, random.Random(1)))
assert len(R_) == 1
s = SVG(556, 256)


def ring(people, cx, cy, r, col, fill):
    n = len(people); at = [(cx + r * math.sin(2 * math.pi * k / n), cy - r * math.cos(2 * math.pi * k / n)) if n > 1 else (cx, cy) for k in range(n)]
    if n == 1: s.path(f"M{cx - 14},{cy - 18} C{cx - 40},{cy - 66} {cx + 40},{cy - 66} {cx + 14},{cy - 19}", color=col, sw=2)
    for k in range(n if n > 1 else 0):
        (x1, y1), (x2, y2) = at[k], at[(k + 1) % n]; d = math.hypot(x2 - x1, y2 - y1); u, v = (x2 - x1) / d, (y2 - y1) / d
        b = 14 if n == 2 else 0                                   # two arrows side by side
        s.path(f"M{x1 + 25 * u - b * v},{y1 + 25 * v + b * u} C{x1 + 0.4 * (x2 - x1) - 1.6 * b * v},{y1 + 0.4 * (y2 - y1) + 1.6 * b * u} {x1 + 0.6 * (x2 - x1) - 1.6 * b * v},{y1 + 0.6 * (y2 - y1) + 1.6 * b * u} {x2 - 25 * u - b * v},{y2 - 25 * v + b * u}", color=col, sw=2)
    for k, (x, y) in enumerate(at): s.circle(x, y, 23, stroke=col, fill=fill, sw=1.8); s.text(x, y + 6, Plain(WHO[people[k]]), size=17, color=col)


L.sort(key=len, reverse=True)
ring(L[0], 86, 92, 58, "blue", "#dde6ff"); ring(L[1], 206, 80, 44, "purple", "#f3e3f5"); ring(L[2], 206, 206, 0, "darkorange", "#ffe2d9")
ring(R_[0], 430, 126, 96, "blue", "#dde6ff")
s.save("img/cycles.svg")
