"""scurve: how often two texts share at least one drawer, against how alike they are."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

meet = lambda x, b, r: 1 - (1 - x ** r) ** b
assert [round(100 * meet(x, 20, 5), 2) for x in (0.3, 0.5, 0.8)] == [4.75, 47.01, 99.96]
W, H, L, B = 540, 320, 66, 64
s = SVG(W, H)
px = lambda x: L + x * (W - L - 26)
py = lambda y: H - B - y * (H - B - 16)
s.line(L, H - B, W - 14, H - B, color="gray", arrow=False); s.line(L, H - B, L, 8, color="gray", arrow=False)
for v in (0, 0.2, 0.4, 0.6, 0.8, 1): s.text(px(v), H - B + 24, Plain(f"{v:g}"), size=18, color="gray")
for v in (0, 0.5, 1): s.text(L - 10, py(v) + 6, Plain(f"{100 * v:g} %"), size=18, color="gray", anchor="end")
s.text((L + W) / 2, H - 10, Plain("how alike two texts are"), size=19)
for b, r, col, x, y, a in ((20, 5, "blue", 0.42, 0.6, "end"), (10, 10, "darkorange", 1, 0.2, "end")):
    s.path("M" + " L".join(f"{px(k / 100):.1f},{py(meet(k / 100, b, r)):.1f}" for k in range(101)), color=col, arrow=False, sw=3)
    s.text(px(x), py(y), Plain(f"{b} pieces of {r}"), size=18, color=col, anchor=a)
s.save("img/scurve.svg")
