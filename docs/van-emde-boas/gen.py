import sys
sys.path.insert(0, "../tools")
from svg import SVG

# U = 16 split into 4 clusters of 4; set {2, 3, 5, 14}
S = {2, 3, 5, 14}
U, C = 16, 4
CW = 30
s = SVG(40 + U * CW + 40, 230)
X0 = 40
mn = min(S)
for x in range(U):
    on = x in S
    col = "red" if x == mn else ("black" if on else "gray")
    s.rect(X0 + x * CW, 150, CW, 30, stroke="red" if x == mn else "black", sw=2 if x == mn else 1, fill="white" if on else "#f2f2f2")
    s.text(X0 + x * CW + CW / 2, 170, "1" if on else "0", color=col)
    s.text(X0 + x * CW + CW / 2, 196, x, size=10, color="gray")
for c in range(C):
    x1, x2 = X0 + c * C * CW + 4, X0 + (c + 1) * C * CW - 4
    s.path(f"M{x1},{140} L{x1},{132} L{x2},{132} L{x2},{140}", color="blue", arrow=False)
    s.text((x1 + x2) / 2, 124, f"cluster {c}", size=12, color="blue")
    nonempty = any(v in S for v in range(c * C, (c + 1) * C) if v != mn)
    sx = X0 + U * CW / 2 - 2 * CW + c * CW
    s.rect(sx, 50, CW, 30, fill="white" if nonempty else "#f2f2f2")
    s.text(sx + CW / 2, 70, "1" if nonempty else "0", color="blue" if nonempty else "gray")
    s.text(sx + CW / 2, 96, c, size=10, color="gray")
    s.line(sx + CW / 2, 82, (x1 + x2) / 2, 112, color="gray", dash=True, arrow=False)
s.text(X0 + U * CW / 2 - 2 * CW - 12, 70, "summary", anchor="end", italic=True, size=13)
s.text(X0, 222, f"min = {mn} is kept at the top and not stored in cluster 0", anchor="start", size=12, color="red")
s.save("img/clusters.svg")

# recursion depth: universe bits halve each level
s = SVG(640, 90 + 5 * 34)
k, y = 32, 20
lv = 0
while True:
    w = k * 14
    s.rect(20, y, w, 24, fill="white")
    s.text(20 + w + 10, y + 17, f"universe 2<tspan baseline-shift=\"super\" font-size=\"9\">{k}</tspan>" + ("" if k > 1 else "  (base case)"), anchor="start", size=13, raw=True)
    if k == 1: break
    k = k - k // 2
    y += 34
    lv += 1
s.text(20, y + 56, f"{lv} levels of recursion for 32-bit keys: log₂ log₂ 2³² = 5", anchor="start", size=13, color="blue")
s.save("img/depth.svg")
