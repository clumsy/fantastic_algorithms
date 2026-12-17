"""sqrt7: the continued fraction of sqrt(7) = [2; 1, 1, 1, 4, 1, 1, 1, 4, ...], its convergents p/q and the values
p^2 - 7 q^2, which stay small and reach 1 at the end of the first period: 8^2 - 7 * 3^2 = 1."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG
n = 7; a0 = math.isqrt(n); m, d, a, period = 0, 1, a0, []
while True:
    m = d * a - m; d = (n - m * m) // d; a = (a0 + m) // d; period.append(a)
    if a == 2 * a0: break
assert period == [1, 1, 1, 4]
terms = [a0] + period * 2
p2, p1, q2, q1, rows = 0, 1, 1, 0, []
for t in terms: p, q = t * p1 + p2, t * q1 + q2; rows.append((t, p, q, p * p - n * q * q)); p2, p1, q2, q1 = p1, p, q1, q
assert rows[3][1:] == (8, 3, 1) and rows[7][1:] == (127, 48, 1)
S = SVG(660, 180)
W = 61
for k, lab in enumerate(["term", "p / q", "p² − 7q²"]): S.text(70, 52 + k * 45, lab, size=14, anchor="end", color="gray")
for i, (t, p, q, v) in enumerate(rows):
    x = 90 + i * W; col = "blue" if v == 1 else "black"
    S.rect(x, 32, W - 6, 28, stroke="gray", fill="#eeeeee" if i == 0 else "white"); S.text(x + (W - 6) / 2, 52, str(t), size=15)
    S.text(x + (W - 6) / 2, 97, f"{p}/{q}", size=15, color=col)
    S.text(x + (W - 6) / 2, 142, str(v).replace("-", "−"), size=16, color=col)
S.text(90 + 4.5 * W, 175, "one period: 1, 1, 1, 4", size=14, color="gray")
S.save("img/sqrt7.svg")
print(rows)
