"""orders: the way through 2 by 2, 4 by 4 and 8 by 8 houses, each made of four copies of the one before."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG


def house(n, number):
    x = y = 0; size = 1
    while size < n:
        q, number = number % 4, number // 4
        if q == 0: x, y = y, x
        if q == 3: x, y = size - 1 - y, size - 1 - x
        y += size * (q in (1, 2)); x += size * (q in (2, 3)); size *= 2
    return x, y


town = {house(4, d): d for d in range(16)}
assert [[town[x, y] for x in range(4)] for y in (3, 2, 1, 0)] == [[5, 6, 9, 10], [4, 7, 8, 11], [3, 2, 13, 12], [0, 1, 14, 15]] and house(8, 27) == (3, 6)
W = 176
s = SVG(3 * W + 2 * 16 + 4, W + 4)
for k, n in enumerate((2, 4, 8)):
    x0, c = 2 + k * (W + 16), W / n
    for i in range(n):
        for j in range(n): s.rect(x0 + i * c, 2 + j * c, c, c, stroke="#dddddd", fill="#dde6ff" if i < n / 2 and j >= n / 2 else "white")
    P = [(x0 + (x + 0.5) * c, 2 + W - (y + 0.5) * c) for x, y in (house(n, d) for d in range(n * n))]
    s.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in P), color="blue", arrow=False, sw=3)
    s.circle(*P[0], 5, stroke="blue", fill="blue")
s.save("img/orders.svg")
