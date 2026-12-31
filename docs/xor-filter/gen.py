"""slots: the four names of the post with their secret digits, the three boxes of each, and the digits in the nine boxes."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

NAMES = {"cat": (5, (1, 4, 7)), "dog": (3, (1, 5, 8)), "emu": (1, (2, 4, 8)), "fox": (7, (3, 5, 7))}
left, order = dict(NAMES), []
while left:
    own = next((b, n) for b in range(1, 10) for n in left if [m for m in left if b in left[m][1]] == [n])
    order.append((own[1], own[0])); del left[own[1]]
assert order == [("emu", 2), ("fox", 3), ("cat", 4), ("dog", 1)]
box = [0] * 10
for n, b in reversed(order): box[b] = (NAMES[n][0] - sum(box[c] for c in NAMES[n][1])) % 10
assert box[1:] == [3, 9, 7, 2, 0, 0, 0, 0, 0] and all(sum(box[b] for b in bs) % 10 == d for d, bs in NAMES.values())
s = SVG(580, 250)
W, Y = 54, 152
X = lambda b: 18 + (b - 1) * W + (b - 1) // 3 * 22 + W / 2
for k, (n, (d, bs)) in enumerate(NAMES.items()):
    x = 85 + 137 * k; on = n == "cat"
    for b in bs: s.line(x, 52, X(b), Y - 3, color="blue" if on else "gray", sw=2.4 if on else 1.3, arrow=False)
    s.rect(x - 42, 14, 84, 38, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=1.4)
    s.text(x - 10, 40, Plain(n), size=21, color="blue" if on else "black"); s.text(x + 25, 40, Plain(str(d)), size=21, color="blue" if on else "gray")
for b in range(1, 10):
    on = b in NAMES["cat"][1]
    s.rect(X(b) - W / 2, Y, W, 46, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=1.4)
    s.text(X(b), Y + 32, Plain(str(box[b])), size=24, color="blue" if on else "black")
    s.text(X(b), Y + 72, Plain(str(b)), size=18, color="gray")
s.save("img/slots.svg")
