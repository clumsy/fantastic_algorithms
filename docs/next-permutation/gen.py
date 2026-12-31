"""steps: from 13542 to 14235. The digit that has to change is orange, and the tail behind it is blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

A = [1, 3, 5, 4, 2]
i = max(k for k in range(4) if A[k] < A[k + 1]); j = max(k for k in range(5) if A[k] > A[i])
B = A[:]; B[i], B[j] = B[j], B[i]
E = B[:i + 1] + B[i + 1:][::-1]
assert (B, E) == ([1, 4, 5, 3, 2], [1, 4, 2, 3, 5])
C, X0 = 54, 8
s = SVG(X0 + 5 * C + 232, 226)
for r, (row, orange, text) in enumerate(((A, {i}, "the tail falls, 3 has to change"), (B, {i, j}, "4 in place of 3"), (E, set(), "the tail turned round"))):
    y = 8 + r * 76
    for k, v in enumerate(row):
        col = "darkorange" if k in orange else "blue" if k > i else "black"
        s.rect(X0 + k * C, y, C, C, stroke=col, fill={"darkorange": "#ffe2d9", "blue": "#dde6ff", "black": "white"}[col], sw=1.8); s.text(X0 + k * C + C / 2, y + 35, Plain(str(v)), size=24)
    s.text(X0 + 5 * C + 16, y + 33, Plain(text), size=17, color="gray", anchor="start")
s.save("img/steps.svg")
