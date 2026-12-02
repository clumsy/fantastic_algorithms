"""The next permutation of 1 3 5 4 2: find the pivot, swap with the next larger element, reverse the suffix."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
A = [1, 3, 5, 4, 2]
i = len(A) - 2
while A[i] >= A[i + 1]: i -= 1
j = len(A) - 1
while A[j] <= A[i]: j -= 1
B = A[:]; B[i], B[j] = B[j], B[i]
C = B[:i + 1] + B[i + 1:][::-1]
CW = 40
rows = [("1. the suffix 5 4 2 is decreasing; the pivot is 3", A, {i: "red"} | {k: "blue" for k in range(i + 1, len(A))}),
        ("2. swap the pivot with the smallest larger value in the suffix, 4", B, {i: "red", j: "red"}),
        ("3. reverse the suffix 5 3 2, still decreasing after the swap, into 2 3 5", C, {k: "blue" for k in range(i + 1, len(A))})]
s = SVG(20 + len(A) * CW + 460, 30 + len(rows) * 56)
for r, (txt, arr, col) in enumerate(rows):
    y = 20 + r * 56
    for k, v in enumerate(arr):
        c = col.get(k, "black")
        s.rect(20 + k * CW, y, CW, 36, stroke=c, sw=2 if c != "black" else 1)
        s.text(20 + k * CW + CW / 2, y + 24, v, size=16, color=c)
    s.text(40 + len(A) * CW, y + 23, txt, anchor="start", size=13, color="gray")
s.save("img/steps.svg")
print(A, B, C)
