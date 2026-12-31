"""threads: the five chambers at the moment when you have come to 1. Both ropes are hanging."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

LEFT, RIGHT = {4: 2, 2: 1}, {4: 5, 2: 3}
ropes, here = [], 4
while here in LEFT:
    last = LEFT[here]
    while last in RIGHT: last = RIGHT[last]
    ropes.append((last, here)); here = LEFT[here]
assert ropes == [(3, 4), (1, 2)] and here == 1
AT = {4: (292, 36), 2: (146, 126), 5: (418, 126), 1: (56, 216), 3: (236, 216)}
s = SVG(470, 252)
for side in (LEFT, RIGHT):
    for a, b in side.items(): s.line(*AT[a], *AT[b], color="#999999", arrow=False, sw=2)
for a, b in ropes:
    (x, y), (p, q) = AT[a], AT[b]
    s.path(f"M{x + 20},{y - 14} C{x + 62},{y - 44} {p + 28},{q + 66} {p + 8},{q + 25}", color="darkorange", dash=True, sw=2.6)
for k, (x, y) in AT.items():
    s.circle(x, y, 23, stroke="blue" if k == here else "black", fill="#dde6ff" if k == here else "white", sw=2.6 if k == here else 1.6); s.text(x, y + 8, Plain(str(k)), size=22, color="blue" if k == here else "black")
s.save("img/threads.svg")
