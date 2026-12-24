"""intervals: coding the message b, a, c with probabilities a 0.6, b 0.3, c 0.1. Each row is the current interval,
stretched to the full width and split in proportion to the probabilities; the chosen symbol's part becomes the next
row. The last interval has width 0.3 x 0.6 x 0.1 = 0.018, so about log2(1/0.018) = 5.8 bits name a point in it;
the shortest binary fraction inside it is computed below."""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, "../tools")
from svg import SVG, Tex

names, probs = "abc", [F(6, 10), F(3, 10), F(1, 10)]
msg = "bac"
cum = [F(0)]
for p in probs: cum.append(cum[-1] + p)
low, width, rows = F(0), F(1), []
for ch in msg:
    i = names.index(ch); rows.append((low, width, i)); low += width * cum[i]; width *= probs[i]
assert width == F(18, 1000)
k = 1
while True:                                       # the shortest k-bit binary fraction m / 2^k with [m, m+1) / 2^k inside the interval
    m = math.ceil(low * 2 ** k)
    if F(m + 1, 2 ** k) <= low + width: break
    k += 1
code = format(m, "b").zfill(k)
s = SVG(680, 330)
X0, W = 60, 500
cols = {"a": "#dde6ff", "b": "#ffdede", "c": "#e4f2e4"}
for r, (lo, wd, chosen) in enumerate(rows):
    y = 30 + r * 80
    for j, ch in enumerate(names):
        x = X0 + W * float(cum[j]); w = W * float(probs[j])
        s.rect(x, y, w, 30, stroke="black" if j == chosen else "#999999", fill=cols[ch] if j == chosen else "none", sw=2 if j == chosen else 1)
        s.text(x + w / 2, y + 20, ch, size=14, italic=True, color="black" if j == chosen else "gray")
    for j in range(4):
        v = lo + wd * cum[j]
        s.text(X0 + W * float(cum[j]), y + 46, f"{float(v):.4g}", size=10, color="gray")
    s.text(X0 - 10, y + 20, f"{r + 1}", size=11, color="gray", anchor="end")
    if r + 1 < len(rows):
        j = chosen; xa, xb = X0 + W * float(cum[j]), X0 + W * float(cum[j + 1])
        s.line(xa, y + 50, X0, y + 78, color="#999999", arrow=False, dash=True); s.line(xb, y + 50, X0 + W, y + 78, color="#999999", arrow=False, dash=True)
y = 30 + 3 * 80
s.text(X0, y + 6, f"final interval [{float(low):.4f}, {float(low + width):.4f}), width 0.3 × 0.6 × 0.1 = 0.018", size=12, anchor="start")
s.text(X0, y + 26, f"log2(1 / 0.018) = {math.log2(1 / 0.018):.2f} bits; the shortest binary fraction inside, 0.{code}₂ = {float(F(m, 2 ** k)):.6g}, sends {k} bits", size=12, color="red", anchor="start")
s.text(X0 + W + 12, 50, Tex("$a$ 0.6"), size=11, color="gray", anchor="start"); s.text(X0 + W + 12, 66, Tex("$b$ 0.3"), size=11, color="gray", anchor="start"); s.text(X0 + W + 12, 82, Tex("$c$ 0.1"), size=11, color="gray", anchor="start")
s.save("img/intervals.svg")
print(float(low), float(low + width), code, k)
