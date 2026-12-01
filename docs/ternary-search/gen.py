import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

f = lambda x: -(x - 6.3) ** 2 / 6 + 5 + 0.6 * math.sin(x / 1.3)
lo, hi = 0.0, 10.0
W, H, L, B = 560, 270, 40, 40
xs = [lo + (hi - lo) * i / 400 for i in range(401)]
ymin, ymax = min(f(x) for x in xs) - 0.3, max(f(x) for x in xs) + 0.6
px = lambda x: L + (x - lo) / (hi - lo) * (W - L - 20)
py = lambda y: H - B - (y - ymin) / (ymax - ymin) * (H - B - 20)
m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
s = SVG(W, H)
# discarded third (f(m1) < f(m2): drop [lo, m1])
s.rect(px(lo), 20, px(m1) - px(lo), H - B - 20, stroke="none", fill="#f1e1e1")
s.text((px(lo) + px(m1)) / 2, 40, "discarded", size=12, color="red")
s.line(L, H - B, W - 10, H - B, arrow=False)
s.path("M" + " L".join(f"{px(x):.1f},{py(f(x)):.1f}" for x in xs), arrow=False, sw=1.5)
for x, name in [(m1, "m₁"), (m2, "m₂")]:
    s.line(px(x), H - B, px(x), py(f(x)), color="blue", dash=True, arrow=False)
    s.circle(px(x), py(f(x)), 4, stroke="blue", fill="blue")
    s.text(px(x), H - B + 18, name, size=13, color="blue")
s.text(px(lo), H - B + 18, "lo", size=13); s.text(px(hi), H - B + 18, "hi", size=13)
s.text(px(m2) + 8, py(f(m2)) - 8, "f(m₁) < f(m₂)", size=12, color="blue", anchor="start")
s.save("img/step.svg")
print("m1", round(m1, 2), round(f(m1), 2), "m2", round(m2, 2), round(f(m2), 2))
