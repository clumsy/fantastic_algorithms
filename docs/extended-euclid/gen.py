"""The extended Euclidean algorithm on 240 and 46, one row per remainder."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

A, B = 240, 46
rows = [(A, None, 1, 0), (B, None, 0, 1)]
r0, r1, x0, x1, y0, y1 = A, B, 1, 0, 0, 1
while r1:
    q = r0 // r1
    rows[-1] = rows[-1][:1] + (q,) + rows[-1][2:]
    r0, r1, x0, x1, y0, y1 = r1, r0 - q * r1, x1, x0 - q * x1, y1, y0 - q * y1
    rows.append((r1, None, x1, y1))
g, x, y = r0, x0, y0
COLS = ["r", "q", "x", "y", f"{A}·x + {B}·y"]
CW, RH, X0, Y0 = 92, 26, 20, 30
s = SVG(X0 * 2 + len(COLS) * CW, Y0 + (len(rows) + 1) * RH + 56)
for c, h in enumerate(COLS):
    s.text(X0 + c * CW + CW / 2, Y0, h, size=13, italic=c < 4)
for i, (r, q, xx, yy) in enumerate(rows):
    yp = Y0 + (i + 1) * RH
    hl = r == g
    s.rect(X0, yp - 17, len(COLS) * CW, RH, fill="#ffe2d9" if hl else "#f6f6f6" if i % 2 else "white", stroke="none")
    for c, v in enumerate((r, q, xx, yy, A * xx + B * yy)):
        s.text(X0 + c * CW + CW / 2, yp, "" if v is None else v, size=13, color="red" if hl and c != 1 else "black")
s.text(X0, Y0 + (len(rows) + 1) * RH + 14, f"each row is the row two above minus q times the row above; the last column always equals r,", anchor="start", size=11, color="gray")
s.text(X0, Y0 + (len(rows) + 1) * RH + 30, f"so the last nonzero remainder gives gcd({A}, {B}) = {g} = {A}·({x}) + {B}·{y} (red)", anchor="start", size=11, color="gray")
s.save("img/steps.svg")
print(g, x, y, rows)
