import sys
sys.path.insert(0, "../tools")
from svg import SVG

S = "abacabacabb"
n = len(S)
d1 = [0] * n
l, r = 0, -1
trace = []
for i in range(n):
    k = 1 if i > r else min(d1[l + r - i], r - i + 1)
    start = k
    while i - k >= 0 and i + k < n and S[i - k] == S[i + k]: k += 1
    d1[i] = k
    trace.append((i, l, r, start, k))
    if i + k - 1 > r: l, r = i - k + 1, i + k - 1
CW = 36
X0 = 50
I = 7
(_, L_, R_, start, k) = trace[I]
s = SVG(X0 + n * CW + 30, 250)
for j, ch in enumerate(S):
    inbox = L_ <= j <= R_
    s.rect(X0 + j * CW, 30, CW, CW, fill="#eef2ff" if inbox else "white")
    s.text(X0 + j * CW + CW / 2, 30 + CW / 2 + 5, ch)
    s.text(X0 + j * CW + CW / 2, 22, j, size=10, color="gray")
    col = "red" if j == I else "blue" if j == L_ + R_ - I else "black"
    s.rect(X0 + j * CW, 72, CW, CW, stroke=col, sw=2 if col != "black" else 1)
    s.text(X0 + j * CW + CW / 2, 72 + CW / 2 + 5, d1[j], color=col)
s.text(X0 - 10, 30 + CW / 2 + 5, "s", italic=True, anchor="end"); s.text(X0 - 10, 72 + CW / 2 + 5, "d₁", italic=True, anchor="end")
c = (L_ + R_) / 2
s.path(f"M{X0 + L_ * CW + 2},{20} L{X0 + L_ * CW + 2},{12} L{X0 + (R_ + 1) * CW - 2},{12} L{X0 + (R_ + 1) * CW - 2},{20}", color="blue", arrow=False)
s.text(X0 + (c + 0.5) * CW, 240, f"rightmost palindrome [{L_}, {R_}], centred at {int(c)}", size=12, color="blue")
mi = L_ + R_ - I
xi, xm = X0 + I * CW + CW / 2, X0 + mi * CW + CW / 2
s.path(f"M{xi},{110} C{xi},{170} {xm},{170} {xm},{112}", color="red")
s.text((xi + xm) / 2, 196, f"d₁[{I}] ≥ min(d₁[{mi}], r − i + 1) = min({d1[mi]}, {R_ - I + 1}) = {start}; then grows to {k}", size=12, color="red")
s.save("img/mirror.svg")
print("d1", d1, "trace i=7", trace[I])
