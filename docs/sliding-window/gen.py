"""All largest windows of a string with exactly three distinct letters, found by two pointers."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

X, K = "abacbbcdcdbcba", 3
def windows(x, k):
    occ, dist, i, j, out = {}, 0, 0, 0, []
    while j < len(x):
        while dist == k:
            occ[x[i]] -= 1
            if occ[x[i]] == 0: dist -= 1
            i += 1
        while j < len(x) and (dist < k or occ.get(x[j], 0)):
            if occ.get(x[j], 0) == 0: dist += 1
            occ[x[j]] = occ.get(x[j], 0) + 1
            j += 1
        if dist == k: out.append((i, j))
    return out
W = windows(X, K)
CW, X0, Y0 = 34, 30, 30
s = SVG(X0 * 2 + len(X) * CW + 90, Y0 + 50 + len(W) * 22 + 44)
for p, c in enumerate(X):
    s.rect(X0 + p * CW, Y0, CW, 30, fill="white")
    s.text(X0 + p * CW + CW / 2, Y0 + 20, c, size=16)
    s.text(X0 + p * CW + CW / 2, Y0 - 8, p, size=10, color="gray")
for r, (i, j) in enumerate(W):
    y = Y0 + 50 + r * 22
    s.rect(X0 + i * CW + 2, y, (j - i) * CW - 4, 14, fill="#eef2ff", stroke="blue")
    s.text(X0 + j * CW + 6, y + 11, "".join(sorted(set(X[i:j]))) + f"  [{i}, {j})", anchor="start", size=11, color="gray")
s.text(14, Y0 + 50 + len(W) * 22 + 22, f"the {len(W)} largest windows with exactly {K} distinct letters: none can grow on either side without a fourth letter", anchor="start", size=11, color="gray")
s.save("img/windows.svg")
print(W)
