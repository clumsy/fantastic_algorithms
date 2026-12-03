"""561 = 3 · 11 · 17 fools Fermat's test, but the squarings of 2^35 reach 1 from 67, not from -1."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

N, A = 561, 2
d, s_ = N - 1, 0
while d % 2 == 0:
    d //= 2; s_ += 1
xs = [pow(A, d, N)]
for _ in range(s_):
    xs.append(xs[-1] * xs[-1] % N)
CW, X0, Y0 = 118, 30, 60
s = SVG(X0 * 2 + len(xs) * CW, 190)
s.text(X0, 24, f"n = {N} = 3 · 11 · 17,  n - 1 = 2^{s_} · {d},  base a = {A}", anchor="start", size=13)
for i, x in enumerate(xs):
    cx = X0 + i * CW + 46
    bad = x == 1 and i > 0 and xs[i - 1] not in (1, N - 1)
    s.rect(cx - 40, Y0, 80, 40, fill="#ffe2d9" if bad else "white", stroke="red" if bad else "black", sw=2 if bad else 1)
    s.text(cx, Y0 + 25, x, size=16, color="red" if bad else "black")
    s.text(cx, Y0 + 58, f"a^({2 ** i}·{d})" if i else f"a^{d}", size=11, color="gray")
    if i:
        s.line(cx - CW + 42, Y0 + 20, cx - 42, Y0 + 20, color="#999999")
        s.text(cx - CW / 2, Y0 + 12, "square", size=9, color="gray")
k = next(i for i in range(1, len(xs)) if xs[i] == 1)
s.text(X0, 150, f"a^560 = 1, so Fermat's test passes; but {xs[k - 1]}² = 1 (mod {N}) with {xs[k - 1]} ≠ ±1, and a prime has no such square root of 1:", anchor="start", size=11, color="gray")
s.text(X0, 166, f"2 is a witness that {N} is composite, and gcd({xs[k - 1]} - 1, {N}) = {__import__('math').gcd(xs[k - 1] - 1, N)} even finds a factor", anchor="start", size=11, color="gray")
s.save("img/witness.svg")
print(d, s_, xs)
