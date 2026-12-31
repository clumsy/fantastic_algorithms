"""climb: the 1 comes in below 2, 4 and 7 and climbs to the top. leave: the 1 is called in, the last one, 7, goes to the top and
sinks. promotion: a larger heap as a company in which everybody outranks the two people below."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain


def climbing(a):
    """the row after each exchange, and where the climber is"""
    out, i = [(a[:], len(a) - 1)], len(a) - 1
    while i and a[(i - 1) // 2] > a[i]:
        p = (i - 1) // 2; a[i], a[p] = a[p], a[i]; i = p; out.append((a[:], i))
    return out


def sinking(a):
    out, i = [(a[:], 0)], 0
    while 2 * i + 1 < len(a):
        c = min((j for j in (2 * i + 1, 2 * i + 2) if j < len(a)), key=lambda j: a[j])
        if a[c] >= a[i]: break
        a[i], a[c] = a[c], a[i]; i = c; out.append((a[:], i))
    return out


def trees(states, words, name):
    W, s = 184, SVG(560, 206)
    for k, ((a, at), word) in enumerate(zip(states, words)):
        def pos(i):
            d = (i + 1).bit_length() - 1; w = 164 / 2 ** d
            return 6 + k * W + w * (i + 1 - 2 ** d + 0.5), 26 + d * 58
        for i in range(1, len(a)):
            (x1, y1), (x2, y2) = pos((i - 1) // 2), pos(i); L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L * 18, (y2 - y1) / L * 18
            s.line(x1 + ux, y1 + uy, x2 - ux, y2 - uy, color="#999999", arrow=False, sw=1.3)
        for i, v in enumerate(a):
            x, y = pos(i)
            s.circle(x, y, 18, stroke="red" if i == at else "black", fill="#ffdede" if i == at else "white", sw=2.2 if i == at else 1.4)
            s.text(x, y + 6, Plain(str(v)), size=19, color="red" if i == at else "black")
        s.text(6 + k * W + 82, 196, Plain(word), size=17, color="gray")
        if k: s.line(k * W - 14, 84, k * W + 8, 84, color="gray", sw=1.6)
    s.save(f"img/{name}.svg")


up = climbing([2, 4, 7, 1]); assert [r for r, _ in up] == [[2, 4, 7, 1], [2, 1, 7, 4], [1, 2, 7, 4]]
trees(up, ["1 comes in", "past the 4", "past the 2"], "climb")
down = sinking([7, 2, 6, 4, 5]); assert [r for r, _ in down] == [[7, 2, 6, 4, 5], [2, 7, 6, 4, 5], [2, 4, 6, 7, 5]]
trees(down, ["7 goes to the top", "2 moves up", "4 moves up"], "leave")

# promotions: the heap as an organisation in which every boss outranks (is smaller than) their staff. When the top
# leaves, the better of the two deputies steps up, then the better of that deputy's staff, down to the bottom; the
# last-hired person (the last array item) fills the one desk left empty.
a = [1, 4, 2, 7, 5, 6, 9, 8, 10, 12]
h = a[:]
hole, moves = 0, []
while 2 * hole + 1 < len(h):
    c = 2 * hole + 1
    if c + 1 < len(h) and h[c + 1] < h[c]: c += 1
    moves.append((c, hole)); h[hole] = h[c]; hole = c
last = len(a) - 1
if hole != last:
    h[hole] = h[last]
h = h[:last]
# the result is a heap holding the original keys but the minimum
assert all(h[(i - 1) // 2] <= h[i] for i in range(1, len(h))) and sorted(h) == sorted(a)[1:]
assert [a[c] for c, _ in moves] == [2, 6]
p = SVG(640, 270)
def tp(i, n=len(a)):
    d = int(math.log2(i + 1)); j = i - (2 ** d - 1); w = 600 / 2 ** d
    return 20 + w * (j + 0.5), 36 + d * 62
for i in range(1, len(a)):
    p.line(*tp((i - 1) // 2), *tp(i), color="gray", arrow=False)
on = {c for c, _ in moves}
for i, v in enumerate(a):
    x, y = tp(i)
    col = "red" if i == 0 else "blue" if i in on else "darkorange" if i == last else "black"
    p.circle(x, y, 17, stroke=col, fill="white", sw=2.2 if col != "black" else 1.5)
    p.text(x, y + 6, v, size=17, color=col)
for c, par in moves:
    (x1, y1), (x2, y2) = tp(c), tp(par)
    p.path(f"M{x1 + 20},{y1 - 6} Q{(x1 + x2) / 2 + 40},{(y1 + y2) / 2} {x2 + 20},{y2 + 8}", color="blue", sw=1.8)
p.text(320, 256, "1 leaves: 2 steps up, then 6; the last hire, 12, takes the empty desk", size=16, color="gray")
p.save("img/promotion.svg")
print("promotion", moves, h)
