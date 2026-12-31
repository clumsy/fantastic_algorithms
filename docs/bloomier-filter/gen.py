"""cells: the nine boxes of the post; the three boxes of Cy are blue and add up to the room 7."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

ROOM = {"Ann": 6, "Bob": 2, "Cy": 7, "Di": 4}
MINE = {"Ann": (1, 4, 7), "Bob": (1, 5, 8), "Cy": (2, 4, 8), "Di": (3, 5, 7)}
left, order = list(ROOM), []
while left:
    b, n = next((b, m[0]) for b in range(1, 10) for m in [[n for n in left if b in MINE[n]]] if len(m) == 1)
    order.append((n, b)); left.remove(n)
assert order == [("Cy", 2), ("Di", 3), ("Ann", 4), ("Bob", 1)]
box = [0] * 10
for n, b in reversed(order): box[b] = (ROOM[n] - sum(box[c] for c in MINE[n])) % 10
assert box[1:] == [2, 3, 4, 4, 0, 0, 0, 0, 0] and all(sum(box[b] for b in MINE[n]) % 10 == ROOM[n] for n in ROOM)
s = SVG(580, 196)
W, Y = 54, 88
X = lambda b: 18 + (b - 1) * W + (b - 1) // 3 * 22 + W / 2
for b in MINE["Cy"]: s.line(290, 50, X(b), Y - 3, color="blue", arrow=False, sw=2.2)
s.rect(222, 12, 136, 38, stroke="blue", fill="#dde6ff", sw=1.8); s.text(290, 38, Plain("Cy, room 7"), size=21, color="blue")
for b in range(1, 10):
    on = b in MINE["Cy"]
    s.rect(X(b) - W / 2, Y, W, 48, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2 if on else 1.3)
    s.text(X(b), Y + 33, Plain(str(box[b])), size=24, color="blue" if on else "black"); s.text(X(b), Y + 76, Plain(str(b)), size=18, color="gray")
s.save("img/cells.svg")
