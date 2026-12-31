"""profile: the three ways to lay the first row of a floor three wide and four long. What sticks out into the second row is blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

W, H = 3, 4


def after_row(covered):
    """every way to fill a row in which some squares are covered: what sticks out then"""
    def go(x, out):
        if x == W: yield tuple(out); return
        if covered[x]: yield from go(x + 1, out + [0]); return
        yield from go(x + 1, out + [1])
        if x + 1 < W and not covered[x + 1]: yield from go(x + 2, out + [0, 0])
    return list(go(0, []))


ways, seen = {(0, 0, 0): 1}, []
for _ in range(H):
    new = {}
    for c, n in ways.items():
        for o in after_row(c): new[o] = new.get(o, 0) + n
    ways = new; seen.append(new)
assert seen[0] == {(1, 1, 1): 1, (1, 0, 0): 1, (0, 0, 1): 1} and seen[1] == {(0, 0, 0): 3, (1, 1, 0): 1, (0, 1, 1): 1}
assert seen[2] == {(1, 1, 1): 3, (0, 0, 1): 4, (1, 0, 0): 4} and seen[3][(0, 0, 0)] == 11
S = 46
s = SVG(3 * (W * S + 46) - 46 + 8, H * S + 8)
for k, tiles in enumerate(([(0, 1), (1, 1), (2, 1)], [(0, 2), (2, 1)], [(0, 1), (1, 2)])):
    x0 = 4 + k * (W * S + 46)
    for y in range(H):
        for x in range(W): s.rect(x0 + x * S, 4 + y * S, S, S, stroke="#bbbbbb", fill="white")
    for x, kind in tiles:
        if kind == 2: s.rect(x0 + x * S + 4, 8, 2 * S - 8, S - 8, stroke="black", fill="#eeeeee", sw=1.8)
        else:
            s.rect(x0 + x * S + 4, 4 + S, S - 8, S - 4, stroke="none", fill="#dde6ff"); s.rect(x0 + x * S + 4, 8, S - 8, S - 4, stroke="none", fill="#eeeeee")
            s.rect(x0 + x * S + 4, 8, S - 8, 2 * S - 8, stroke="blue", sw=2.2)
s.save("img/profile.svg")
