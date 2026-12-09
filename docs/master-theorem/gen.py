"""levels: the cost of each level of the recursion tree, as a horizontal bar, for three recurrences on n = 2^6:
T(n) = 3T(n/2) + n (leaves dominate), 2T(n/2) + n (every level equal) and 2T(n/2) + n^2 (root dominates)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

m, n = 6, 64
cases = [("3T(n/2) + n", 3, 1, "Θ(n¹·⁵⁸⁵): the leaves dominate"),
         ("2T(n/2) + n", 2, 1, "Θ(n log n): every level the same"),
         ("2T(n/2) + n²", 2, 2, "Θ(n²): the root dominates")]
s = SVG(680, 250)
for c, (name, a, d, ans) in enumerate(cases):
    lv = [a ** i * (n / 2 ** i) ** d for i in range(m)] + [a ** m]
    top = max(lv); X = 20 + c * 210; W = 180
    s.text(X + W / 2, 22, "T(n) = " + name, size=13)
    for i, v in enumerate(lv):
        y = 40 + i * 24; w = max(1.5, W * v / top)
        s.rect(X + (W - w) / 2, y, w, 16, stroke="red" if i == m else "blue", fill="#ffdede" if i == m else "#dde6ff")
        s.text(X + W + 2, y + 12, int(v), size=9, color="gray", anchor="start")
    s.text(X + W / 2, 40 + (m + 1) * 24 + 14, ans, size=11, color="gray")
    s.text(X + W / 2, 40 + (m + 1) * 24 + 30, f"total {int(sum(lv))}", size=11, color="gray")
s.save("img/levels.svg")
print([[int(a ** i * (n / 2 ** i) ** d) for i in range(m)] + [a ** m] for _, a, d, _ in cases])
