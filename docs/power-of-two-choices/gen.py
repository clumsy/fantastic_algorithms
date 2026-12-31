"""loads: a hundred thousand customers at as many tills, without looking (grey) and at the shorter of two (blue)."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(4)
N = 100000


def queues(d):
    q = [0] * N
    for _ in range(N):
        t = min((random.randrange(N) for _ in range(d)), key=q.__getitem__); q[t] += 1
    return [q.count(k) for k in range(max(q) + 1)]


one, two = queues(1), queues(2)
assert len(one) - 1 == 8 and len(two) - 1 == 3
W, H, B, X0 = 560, 300, 238, 62
s = SVG(W, H)
top = 60000; C = (W - X0 - 10) / 9
for v in (0, 25000, 50000): y = B - v / top * 218; s.line(X0, y, W - 6, y, color="#dddddd" if v else "gray", arrow=False); s.text(X0 - 8, y + 6, Plain(f"{v:,}"), size=16, color="gray", anchor="end")
for k in range(9):
    x = X0 + k * C
    for j, (h, col, fill) in enumerate(((one, "#999999", "#dddddd"), (two, "blue", "#dde6ff"))):
        n = h[k] if k < len(h) else 0; b = max(3 if n else 0, n / top * 218)
        if n: s.rect(x + 6 + j * 21, B - b, 19, b, stroke=col, fill=fill, sw=1.6)
    s.text(x + C / 2, B + 22, Plain(str(k)), size=18, color="gray")
s.text((X0 + W) / 2, 292, Plain("people at a till"), size=18)
s.text(W - 14, 90, Plain("without looking"), size=18, color="gray", anchor="end"); s.text(W - 14, 116, Plain("shorter of two"), size=18, color="blue", anchor="end")
s.save("img/loads.svg")
