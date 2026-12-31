"""sorted: the endings of banana in the order of a dictionary, where each begins, and the letters it shares with the one above
(blue)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

S = "banana"
n = len(S)
sa = sorted(range(n), key=lambda i: S[i:])
rank = [0] * n
for r, p in enumerate(sa): rank[p] = r
lcp = [0] * n
h = 0
for i in range(n):
    if rank[i] > 0:
        j = sa[rank[i] - 1]
        while i + h < n and j + h < n and S[i + h] == S[j + h]: h += 1
        lcp[rank[i]] = h
        if h: h -= 1
    else:
        h = 0

CW, X0, RH = 40, 218, 42
s = SVG(X0 + n * CW + 8, 44 + n * RH)
for x, t in ((60, "from place"), (158, "shares")): s.text(x, 24, Plain(t), size=19, color="gray")
s.text(X0 + n * CW / 2, 24, Plain("ending"), size=19, color="gray")
for r, p in enumerate(sa):
    y = 38 + r * RH
    s.text(60, y + 25, Plain(str(p)), size=21); s.text(158, y + 25, Plain(str(lcp[r]) if r else "\u2013"), size=21, color="blue" if lcp[r] else "gray")
    for k, ch in enumerate(S[p:]):
        s.rect(X0 + k * CW, y, CW, RH - 8, stroke="#999999", fill="#dde6ff" if r and k < lcp[r] else "white")
        s.text(X0 + k * CW + CW / 2, y + 25, Plain(ch), size=21)
assert sa == [5, 3, 1, 0, 4, 2] and lcp == [0, 1, 3, 0, 0, 2]
s.save("img/sorted.svg")
