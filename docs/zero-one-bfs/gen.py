"""maze: three rows of five cells with the number of walls to get to each, and the way with a single wall in orange."""
import sys
from collections import deque
sys.path.insert(0, "../tools")
from svg import SVG, Plain

MAZE = ["..#..", "#.#.#", "...#."]
dist, row, before = {(0, 0): 0}, deque([(0, 0)]), {}
while row:
    r, c = row.popleft()
    for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        q = (r + a, c + b)
        if not (0 <= q[0] < 3 and 0 <= q[1] < 5): continue
        w = MAZE[q[0]][q[1]] == "#"
        if dist[(r, c)] + w < dist.get(q, 99): dist[q] = dist[(r, c)] + w; before[q] = (r, c); (row.append if w else row.appendleft)(q)
way = [(2, 4)]
while way[-1] != (0, 0): way.append(before[way[-1]])
name = lambda q: "abcdefghijklmno"[q[0] * 5 + q[1]]
assert "".join(name(q) for q in reversed(way)) == "abglmno" and dist[(2, 4)] == 1 and dist[(0, 4)] == 1 and dist[(1, 4)] == 2
C = 66
s = SVG(5 * C + 8, 3 * C + 8); P = lambda q: (4 + q[1] * C + C / 2, 4 + q[0] * C + C / 2)
for r in range(3):
    for c in range(5):
        wall = MAZE[r][c] == "#"; s.rect(4 + c * C, 4 + r * C, C, C, stroke="#777777", fill="#777777" if wall else "white", sw=1.2)
for a, b in zip(way[::-1], way[-2::-1]): (x1, y1), (x2, y2) = P(a), P(b); s.line(x1, y1 + 14, x2, y2 + 14, color="darkorange", arrow=b == way[0], sw=4)
for r in range(3):
    for c in range(5):
        q = (r, c); x, y = P(q); wall = MAZE[r][c] == "#"
        s.text(x - 21, y - 14, Plain(name(q)), size=17, color="white" if wall else "gray"); s.text(x + 19, y - 8, Plain(str(dist[q])), size=22, color="white" if wall else "black")
s.save("img/maze.svg")
