import sys
sys.path.insert(0, "../tools")
from svg import SVG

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

CW = 30
X0 = 150
# 1. sorted suffixes with SA and LCP, query "ana" range highlighted
q = "ana"
rows = len(sa)
s = SVG(X0 + n * CW + 40, 50 + rows * 32)
s.text(30, 28, "i", italic=True)
s.text(75, 28, "SA[i]", italic=True)
s.text(125, 28, "LCP", italic=True)
s.text(X0 + n * CW / 2, 28, "suffix", italic=True)
for r, p in enumerate(sa):
    y = 40 + r * 32
    match = S[p:].startswith(q)
    s.text(30, y + 20, r, size=13, color="gray")
    s.text(75, y + 20, p, color="red" if match else "black")
    s.text(125, y + 20, lcp[r] if r else "–", color="blue" if r and lcp[r] else "black")
    for k, ch in enumerate(S[p:]):
        common = r > 0 and k < lcp[r]
        s.rect(X0 + k * CW, y, CW, 26, stroke="red" if match and k < len(q) else "black", sw=2 if match and k < len(q) else 1,
               fill="#eef2ff" if common else "white")
        s.text(X0 + k * CW + CW / 2, y + 18, ch, color="red" if match and k < len(q) else "black")
s.save("img/sorted.svg")
print("sa", sa, "lcp", lcp, "ana at", sorted(p for p in sa if S[p:].startswith(q)))
