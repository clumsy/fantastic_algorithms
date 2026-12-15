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

# two jugs: 4 litres from jugs of 5 and 3. Fill the 5, pour into the 3, empty the 3, and so on; the 5 is filled
# twice and the 3 emptied twice, so 4 = 2 * 5 - 2 * 3, a Bezout combination.
A, B = 5, 3
steps, x, y, fills, empties = [("start", 0, 0)], 0, 0, 0, 0
while x != 4:
    if x == 0: x = A; fills += 1; steps.append(("fill 5", x, y))
    elif y == B: y = 0; empties += 1; steps.append(("empty 3", x, y))
    else: t = min(x, B - y); x -= t; y += t; steps.append(("pour 5 → 3", x, y))
y = 0; empties += 1; steps.append(("empty 3", x, y))
assert x == fills * A - empties * B == 4 and (fills, empties) == (2, 2)
s = SVG(640, 230)
for i, (what, x, y) in enumerate(steps):
    cx = 30 + i * 75
    for j, (cap, have) in enumerate(((A, x), (B, y))):
        bx, h = cx + j * 30, cap * 22
        s.rect(bx, 160 - h, 24, h, stroke="black", fill="none", sw=1.5)
        if have: s.rect(bx, 160 - have * 22, 24, have * 22, stroke="none", fill="#dde6ff")
        s.text(bx + 12, 154 - have * 22 if have else 154, have, size=12, color="blue" if have else "gray")
    s.text(cx + 27, 184, what, size=11, color="gray")
s.text(320, 218, f"the 5 is filled {fills} times, the 3 emptied {empties} times: 4 = 2 · 5 − 2 · 3", size=13, color="red")
s.save("img/jugs.svg")
print("jugs", steps)
