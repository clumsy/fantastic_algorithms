"""tree: the prices of the four offers for 0 to 7 hours, and below them who has which place."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

OFFERS = {"A": (0, 7), "B": (2, 0), "C": (0.5, 4), "D": (1.5, 2)}
COL = {"A": "purple", "B": "blue", "C": "darkorange", "D": "#999999"}
price = lambda n, x: OFFERS[n][0] * x + OFFERS[n][1]
place = {}


def comes(lo, hi, f):
    if (lo, hi) not in place: place[lo, hi] = f; return
    mid = (lo + hi) // 2; g = place[lo, hi]
    if price(f, mid) < price(g, mid): f, g = g, f
    place[lo, hi] = g
    if lo == hi: return
    if price(f, lo) < price(g, lo): comes(lo, mid, f)
    elif price(f, hi) < price(g, hi): comes(mid + 1, hi, f)


for n in "ABCD": comes(0, 7, n)
assert place == {(0, 7): "C", (0, 3): "B", (4, 7): "A"}
for x in range(8): assert min(price(n, x) for (a, b), n in place.items() if a <= x <= b) == min(price(n, x) for n in OFFERS)
L, R, T, B = 46, 486, 12, 212
s = SVG(530, 362)
px = lambda x: L + x / 7 * (R - L)
py = lambda y: B - y / 14 * (B - T)
s.line(L, B, R, B, color="gray", arrow=False)
for x in range(8): s.text(px(x), B + 22, Plain(str(x)), size=17, color="gray")
for y in (0, 5, 10): s.text(L - 12, py(y) + 6, Plain(str(y)), size=17, color="gray", anchor="end")
low = [min(price(n, x / 20) for n in OFFERS) for x in range(141)]
s.path("M" + " L".join(f"{px(x / 20):.1f},{py(v):.1f}" for x, v in enumerate(low)), color="#cccccc", arrow=False, sw=11)
for n in OFFERS:
    s.line(px(0), py(price(n, 0)), px(7), py(price(n, 7)), color=COL[n], arrow=False, sw=2.4, dash=n == "D")
    s.text(R + 10, py(price(n, 7)) + {"A": 16, "C": -2}.get(n, 6), Plain(n), size=20, color=COL[n], anchor="start")
for (lo, hi), n in place.items():
    y = 252 if hi - lo == 7 else 312
    if y > 252: s.line((px(0) + px(7)) / 2, 288, (px(lo) + px(hi)) / 2, y, color="#999999", arrow=False, sw=1.4)
    s.rect(px(lo), y, px(hi) - px(lo), 36, stroke=COL[n], fill="none", sw=2)
    s.text((px(lo) + px(hi)) / 2, y + 25, Plain(f"{n}, {lo} to {hi} hours"), size=18, color=COL[n])
s.save("img/tree.svg")
