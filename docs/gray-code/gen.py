"""The 4-bit reflected Gray code: binary counting beside it, the bit that changes at each step
in red, and the reflection that builds n + 1 bits from n."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

n = 4
s = SVG(480, 348)
X0, Y0, DY = 60, 34, 17.5
s.text(X0 + 30, 18, "i", size=12, color="gray", italic=True)
s.text(X0 + 110, 18, "binary", size=12, color="gray")
s.text(X0 + 230, 18, Tex(r"Gray code $i \oplus (i \gg 1)$"), size=12, color="gray")
for i in range(2 ** n):
    y = Y0 + i * DY
    g, gp = i ^ (i >> 1), (i - 1) ^ ((i - 1) >> 1) if i else None
    s.text(X0 + 30, y, i, size=11, color="gray")
    b = format(i, "04b"); bp = format(i - 1, "04b") if i else b
    for k, ch in enumerate(b):
        s.text(X0 + 90 + k * 14, y, ch, size=12, color="black" if ch == bp[k] or not i else "#999999")
    gb = format(g, "04b"); gpb = format(gp, "04b") if i else gb
    for k, ch in enumerate(gb):
        changed = i and ch != gpb[k]
        s.text(X0 + 200 + k * 18, y, ch, size=13, color="red" if changed else "black")
    if i:
        flips = sum(1 for a, c in zip(b, bp) if a != c)
        s.text(X0 + 150, y, f"{flips}", size=10, color="#999999")
    if i == 2 ** (n - 1) - 1:
        s.line(X0 + 190, y + 5, X0 + 280, y + 5, color="blue", dash=True, arrow=False)
s.text(X0 + 150, Y0 - 16, "bits", size=9, color="#999999")
s.text(X0 + 290, Y0 + 7 * DY + 9, "mirror", size=11, color="blue", anchor="start")
s.text(14, 324, "binary changes up to 4 bits at a step (the grey count); the Gray code changes exactly one (red)", size=11, color="gray", anchor="start")
s.text(14, 340, "the second half is the first half read backwards, with a 1 in front", size=11, color="gray", anchor="start")
s.save("img/codes.svg")
