"""561 = 3 · 11 · 17 fools Fermat's test, but the squarings of 2^35 reach 1 from 67, not from -1."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

N, A = 561, 2
d, s_ = N - 1, 0
while d % 2 == 0:
    d //= 2; s_ += 1
xs = [pow(A, d, N)]
for _ in range(s_):
    xs.append(xs[-1] * xs[-1] % N)
CW, X0, Y0 = 130, 6, 16
s = SVG(X0 * 2 + len(xs) * CW - 34, 116)
for i, x in enumerate(xs):
    cx = X0 + i * CW + 46
    bad = x == 1 and i > 0 and xs[i - 1] not in (1, N - 1)
    s.rect(cx - 40, Y0, 80, 40, fill="#ffe2d9" if bad else "white", stroke="red" if bad else "black", sw=2 if bad else 1)
    s.text(cx, Y0 + 27, x, size=21, color="red" if bad else "black")
    s.text(cx, Y0 + 64, Plain(f"{2 ** i * d} twos"), size=18, color="gray")
    if i:
        s.line(cx - CW + 42, Y0 + 20, cx - 42, Y0 + 20, color="gray")
        s.text(cx - CW / 2, Y0 - 1, Plain("square"), size=17, color="gray")
assert xs == [263, 166, 67, 1, 1]
s.save("img/witness.svg")
