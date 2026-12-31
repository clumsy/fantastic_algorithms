"""circle: five children after the first has gone, and the same four counted anew. eight: eleven children, every second one goes,
when exactly eight are left."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain


def place(p, n, cx, cy, r):
    a = math.pi / 2 - 2 * math.pi * p / n
    return cx + r * math.cos(a), cy - r * math.sin(a)


s = SVG(560, 250)
for cx, new in ((130, False), (420, True)):
    for p in range(5):
        x, y = place(p, 5, cx, 128, 84); gone = p == 2; first = p == 3
        if gone and new: continue
        s.circle(x, y, 23, stroke="#aaaaaa" if gone else "blue" if first else "black", fill="none" if gone else "#dde6ff" if first else "white", dash=gone, sw=1.2 if gone else 2 if first else 1.4)
        s.text(x, y + 7, Plain(str(p + 1)), size=21, color="#aaaaaa" if gone else "blue" if first else "black")
        if new:
            X, Y = place(p, 5, cx, 128, 44); s.text(X, Y + 7, Plain(str((p - 3) % 5 + 1)), size=20, color="darkorange")
s.line(240, 128, 310, 128, color="gray", sw=2)
s.text(420, 134, Plain("new"), size=16, color="darkorange")
s.save("img/circle.svg")

n = 11; gone = (1, 3, 5)
circle, i = list(range(n)), 0
while len(circle) > 1: i = (i + 1) % len(circle); circle.pop(i)
assert circle == [6]
s = SVG(300, 290)
for p in range(n):
    x, y = place(p, n, 150, 145, 118); off = p in gone; on = p == 6
    s.circle(x, y, 22, stroke="#aaaaaa" if off else "blue" if on else "black", fill="none" if off else "#dde6ff" if on else "white", dash=off, sw=1.2 if off else 2.4 if on else 1.4)
    s.text(x, y + 7, Plain(str(p + 1)), size=20, color="#aaaaaa" if off else "blue" if on else "black")
s.text(150, 151, Plain("8 left"), size=20, color="gray")
s.save("img/eight.svg")
