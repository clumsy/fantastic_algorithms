"""How Floyd-Rivest brackets the k-th element with two elements of a small sample."""
import random
import sys
sys.path.insert(0, "../tools")
from svg import SVG

rnd = random.Random(3)
N, K, S = 60, 30, 12
vals = sorted(rnd.random() for _ in range(N))
sample = sorted(rnd.sample(range(N), S))        # ranks of the sampled elements
# pick sample elements just below and above rank K (by sample order statistics)
lo = max(r for r in sample if r < K - 2)
hi = min(r for r in sample if r > K + 2)
X0, W = 40, 680
x = lambda r: X0 + W * (r + 0.5) / N
s = SVG(X0 + W + 40, 190)
s.text(X0, 20, "all n elements, in sorted order (the algorithm never sorts them)", anchor="start", size=12, color="gray")
for r in range(N):
    col = "blue" if r in sample else "#bbbbbb"
    if r == K: col = "red"
    s.line(x(r), 70, x(r), 70 - (18 if r in sample or r == K else 10), color=col, arrow=False, sw=3 if r in sample or r == K else 1.5)
s.line(X0, 72, X0 + W, 72, color="gray", arrow=False)
s.text(x(K), 44, "k-th", color="red", size=12)
s.text(x(lo), 92, "u", color="blue", italic=True); s.text(x(hi), 92, "v", color="blue", italic=True)
s.rect(X0, 108, x(lo) - X0, 18, stroke="gray", fill="#eeeeee")
s.rect(x(lo), 108, x(hi) - x(lo), 18, stroke="red", fill="#ffe5e5")
s.rect(x(hi), 108, X0 + W - x(hi), 18, stroke="gray", fill="#eeeeee")
s.text((X0 + x(lo)) / 2, 121, "below u: only counted", size=11, color="gray")
s.text((x(lo) + x(hi)) / 2, 121, "kept", size=11, color="red")
s.text((x(hi) + X0 + W) / 2, 121, "above v: only counted", size=11, color="gray")
s.text(X0, 152, "blue: the random sample; u and v are chosen from it so that the k-th element almost surely lies between them", anchor="start", size=12, color="blue")
s.text(X0, 174, "one pass sorts every element into one of three groups; the search continues only in the small middle one", anchor="start", size=12, color="gray")
s.save("img/bracket.svg")
