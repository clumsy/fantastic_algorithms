"""0-1 BFS on a small grid: entering a dark cell costs 1, a light cell 0; distances from the top left."""
import sys
from collections import deque
sys.path.insert(0, "../tools")
from svg import SVG
G = ["..##....",
     ".#..##.#",
     ".#.#...#",
     "...#.#..",
     "##...#.#",
     ".#.##...", ]
R, Cn = len(G), len(G[0])
INF = 10 ** 9
dist = [[INF] * Cn for _ in range(R)]
dist[0][0] = 0
dq = deque([(0, 0)])
while dq:
    r, c = dq.popleft()
    for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        rr, cc = r + dr, c + dc
        if 0 <= rr < R and 0 <= cc < Cn:
            w = 1 if G[rr][cc] == "#" else 0
            if dist[r][c] + w < dist[rr][cc]:
                dist[rr][cc] = dist[r][c] + w
                (dq.appendleft if w == 0 else dq.append)((rr, cc))
CS = 40
s = SVG(Cn * CS + 40, R * CS + 70)
for r in range(R):
    for c in range(Cn):
        x, y = 20 + c * CS, 20 + r * CS
        dark = G[r][c] == "#"
        s.rect(x, y, CS, CS, stroke="black", fill="#bbbbbb" if dark else "white")
        s.text(x + CS / 2, y + CS / 2 + 5, dist[r][c], color="blue" if dist[r][c] == 0 else "black")
s.text(20, R * CS + 42, "dark cells cost 1 to enter, light cells 0;", anchor="start", size=12, color="gray")
s.text(20, R * CS + 60, "numbers are distances from the top-left cell", anchor="start", size=12, color="gray")
s.save("img/grid.svg")
print(dist)
