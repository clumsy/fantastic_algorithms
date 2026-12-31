"""pairs: the nine slips of the post. Two different slips that leave together are joined by an arc, and those left over are blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

SLIPS = "ABBCAABAA"
name, left, pairs = None, [], []
for i, x in enumerate(SLIPS):
    if not left: name, left = x, [i]
    elif x == name: left.append(i)
    else: pairs.append((left.pop(), i))
assert name == "A" and len(left) == 3 and pairs == [(0, 1), (2, 3), (5, 6)]
STEP, W, H, Y = 60, 40, 50, 46
s = SVG(20 + STEP * len(SLIPS), Y + H + 8)
cx = lambda i: 10 + STEP * (i + 0.5)
for a, b in pairs:
    s.path(f"M{cx(a)},{Y} C{cx(a)},{Y - 44} {cx(b)},{Y - 44} {cx(b)},{Y}", color="gray", dash=True, arrow=False, sw=1.8)
for i, x in enumerate(SLIPS):
    on = i in left
    s.rect(cx(i) - W / 2, Y, W, H, stroke="blue" if on else "gray", fill="#dde6ff" if on else "white", sw=2.4 if on else 1.2)
    s.text(cx(i), Y + H / 2 + 8, Plain(x), size=24, color="blue" if on else "gray")
s.save("img/pairs.svg")
