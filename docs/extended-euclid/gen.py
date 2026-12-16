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
s = SVG(640, 240)
for i, (what, x, y) in enumerate(steps):
    cx = 30 + i * 75
    for j, (cap, have) in enumerate(((A, x), (B, y))):
        bx, h = cx + j * 30, cap * 22
        s.rect(bx, 160 - h, 24, h, stroke="black", fill="none", sw=1.5)
        if have: s.rect(bx, 160 - have * 22, 24, have * 22, stroke="none", fill="#dde6ff")
        s.text(bx + 12, 154 - have * 22 if have else 154, have, size=16, color="blue" if have else "gray")
    s.text(cx + 27, 186, what.split()[0], size=16, color="gray")
s.text(320, 226, f"filled {fills} times, emptied {empties} times: 4 = 2 · 5 − 2 · 3", size=17, color="red")
s.save("img/jugs.svg")
print("jugs", steps)

# squares: cut the largest possible squares off a 26 x 10 rectangle, then off what is left, and so on. The numbers of
# squares of each size are Euclid's quotients 2, 1, 1, 2, and the last square, 2 x 2, tiles everything: the gcd.
W, H = 26, 10
cuts, a, b = [], W, H
while b:
    q = a // b
    cuts.append((b, q)); a, b = b, a - q * b
assert [q for _, q in cuts] == [2, 1, 1, 2] and cuts[-1][0] == 2
s = SVG(640, 300)
U, X0, Y0 = 20, 40, 30
cols = ["#dde6ff", "#dff2dd", "#ffe2d9", "#f3e0ff"]
x, y, w, h, k = 0, 0, W, H, 0          # the remaining rectangle, wider (k even) or taller (k odd)
for side, q in cuts:
    for j in range(q):
        if w >= h:
            s.rect(X0 + (x + j * side) * U, Y0 + y * U, side * U, side * U, stroke="black", fill=cols[k % 4], sw=1.5)
            s.text(X0 + (x + j * side + side / 2) * U, Y0 + (y + side / 2) * U + 6, side, size=17)
        else:
            s.rect(X0 + x * U, Y0 + (y + j * side) * U, side * U, side * U, stroke="black", fill=cols[k % 4], sw=1.5)
            s.text(X0 + (x + side / 2) * U, Y0 + (y + j * side + side / 2) * U + 6, side, size=17)
    if w >= h: x += q * side; w -= q * side
    else: y += q * side; h -= q * side
    k += 1
s.text(X0, Y0 + H * U + 32, "26 = 2 · 10 + 6,  10 = 1 · 6 + 4,  6 = 1 · 4 + 2,  4 = 2 · 2", size=17, anchor="start")
s.text(X0, Y0 + H * U + 58, "the smallest square, 2 × 2, tiles the whole rectangle: gcd(26, 10) = 2", size=16, color="gray", anchor="start")
s.save("img/squares.svg")
print("squares", cuts)
