"""front: twenty laptops by speed and battery. The blue ones aren't beaten by any other, and the rectangle is what one of them beats."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(7)
P = [(round(random.uniform(1, 9.5), 1), round(random.uniform(1, 9.5), 1)) for _ in range(20)]
front, best = [], -1
for x, y in sorted(P, key=lambda p: (-p[0], -p[1])):
    if y > best: front.append((x, y)); best = y
front.sort()
assert len(front) == 4 and not any(q[0] >= p[0] and q[1] >= p[1] and q != p for p in front for q in P)
U, X0, Y0 = 36, 12, 8
X = lambda v: X0 + v * 1.36 * U
Y = lambda v: Y0 + (10 - v) * U * 0.8
s = SVG(X0 + 13.6 * U + 14, Y0 + 8 * U + 36)
fx, fy = front[1]
s.rect(X(0), Y(fy), X(fx) - X(0), Y(0) - Y(fy), fill="#dde6ff", stroke="none")
s.line(X(0), Y(0), X(10), Y(0), color="gray"); s.line(X(0), Y(0), X(0), Y(10), color="gray")
s.text(X(5), Y(0) + 27, Plain("faster"), size=19, color="gray"); s.text(X(0) + 14, 22, Plain("longer battery"), size=19, color="gray", anchor="start")
d = f"M{X(0)},{Y(front[0][1])}"
for (x1, y1), y2 in zip(front, [y for _, y in front[1:]] + [0]): d += f" L{X(x1)},{Y(y1)} L{X(x1)},{Y(y2)}"
s.path(d, color="blue", arrow=False, dash=True, sw=2)
for p in P: s.circle(X(p[0]), Y(p[1]), 7, fill="blue" if p in front else "white", stroke="blue" if p in front else "black", sw=1.5)
s.save("img/front.svg")
