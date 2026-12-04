"""A window of k = 5 over an array drawn as bars: the values kept in the monotonic queue
(blue, decreasing from front to back), the ones a later larger value removed (dashed),
and the maximum at the front."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

a = [4, 7, 2, 9, 3, 6, 5, 1, 8, 2, 6, 3]
k, at = 5, 7                                       # the window ends at index 7
q = []
for i in range(at + 1):
    while q and a[q[-1]] <= a[i]:
        q.pop()
    q.append(i)
    while q[0] <= i - k:
        q.pop(0)
W, B, BW, SC = 480, 220, 30, 18
x = lambda i: 30 + i * 36
s = SVG(W, 296)
s.rect(x(at - k + 1) - 5, B - 9.6 * SC - 8, (k - 1) * 36 + BW + 10, 9.6 * SC + 16, stroke="gray", dash=True)
s.text(x(at - k + 1) - 5, B - 9.6 * SC - 14, f"window of k = {k}", size=11, color="gray", anchor="start")
for i, v in enumerate(a):
    inq, inw = i in q, at - k + 1 <= i <= at
    color = "blue" if inq else ("#999999" if inw else "#dddddd")
    s.rect(x(i), B - v * SC, BW, v * SC, stroke=color, fill="#dde6ff" if inq else "none", dash=inw and not inq, sw=2 if inq else 1)
    s.text(x(i) + BW / 2, B - v * SC - 5, v, size=12, color="black" if i <= at else "#999999")
    s.text(x(i) + BW / 2, B + 16, i, size=10, color="gray")
s.line(20, B, W - 10, B, color="gray", arrow=False)
for n, i in enumerate(q):
    s.text(x(i) + BW / 2, B + 34, "front" if n == 0 else ("back" if n == len(q) - 1 else ""), size=11, color="blue")
s.text(14, 270, f"the queue holds indices {q}, values {[a[i] for i in q]}: decreasing, and the front is the maximum", size=11, color="gray", anchor="start")
s.text(14, 286, f"3 left when 6 arrived; the next value, {a[at + 1]}, will remove 1, 5 and 6, and 9 leaves when the window passes it", size=11, color="gray", anchor="start")
s.save("img/window.svg")
print(q)
