"""window: the seven days on the evening of the fifth. Blue bars are in the queue, the frame holds the last three days."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T, K, NOW = [18, 21, 19, 17, 16, 23, 20], 3, 4
q = []
for i in range(NOW + 1):
    while q and T[q[-1]] <= T[i]: q.pop()
    q.append(i)
    if q[0] <= i - K: q.pop(0)
assert [T[i] for i in q] == [19, 17, 16]
C, X0, B = 74, 12, 232
s = SVG(X0 * 2 + 7 * C, 276)
top = lambda v: B - (v - 8) * 13
s.rect(X0 + (NOW - K + 1) * C + 2, 10, K * C - 4, B - 2, stroke="gray", dash=True, sw=1.6)
for i, t in enumerate(T):
    on = i in q; col = "blue" if on else "#999999" if i <= NOW else "#cccccc"
    s.rect(X0 + i * C + 14, top(t), C - 28, B - top(t), stroke=col, fill="#dde6ff" if on else "none", sw=2.4 if on else 1.4, dash=i > NOW)
    s.text(X0 + i * C + C / 2, top(t) - 9, Plain(str(t)), size=20, color="blue" if on else "gray")
    s.text(X0 + i * C + C / 2, B + 36, Plain(str(i + 1)), size=18, color="black" if i <= NOW else "gray")
s.line(X0, B, X0 + 7 * C, B, color="gray", arrow=False)
s.save("img/window.svg")
