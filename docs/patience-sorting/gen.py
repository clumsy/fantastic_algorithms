"""piles: the eight cards after the game, and the way back from the last pile through all neighbours."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

CARDS = [5, 2, 8, 6, 3, 6, 9, 7]
piles, back = [], {}
for k, c in enumerate(CARDS):
    p = next((i for i, pile in enumerate(piles) if CARDS[pile[-1]] >= c), len(piles))
    back[k] = piles[p - 1][-1] if p else None
    piles.append([k]) if p == len(piles) else piles[p].append(k)
way, k = [], piles[-1][-1]
while k is not None: way.append(k); k = back[k]
assert [[CARDS[k] for k in p] for p in piles] == [[5, 2], [8, 6, 3], [6], [9, 7]] and [CARDS[k] for k in way] == [7, 6, 3, 2]
W, H, STEP, X0 = 74, 96, 40, 14
s = SVG(X0 * 2 + 4 * W + 3 * 66, 196)
AT = {k: (X0 + i * (W + 66), 8 + j * STEP) for i, p in enumerate(piles) for j, k in enumerate(p)}
for p in piles:
    for k in p:
        x, y = AT[k]; on = k in way
        s.rect(x, y, W, H, stroke="darkorange" if on else "black", fill="#ffe2d9" if on else "white", sw=2.6 if on else 1.5)
        s.text(x + 17, y + 28, Plain(str(CARDS[k])), size=22, color="darkorange" if on else "black")
for a, b in zip(way, way[1:]):
    (x, y), (p, q) = AT[a], AT[b]
    s.line(x - 4, y + 48, p + W + 5, q + 48, color="darkorange", sw=2.6)
s.save("img/piles.svg")
