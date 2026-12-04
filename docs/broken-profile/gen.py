"""Broken profile DP on a 6-wide board: the cells filled so far (grey), the cell being decided
(red outline), and the profile - for each of the next 6 cells, whether a vertical domino from
above already covers it (blue). Right: a 6 x 6 tiling, one of the 6728."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(3)
w, h = 6, 6
S = 26


def tilings(w, h):
    dp = {0: 1}
    for y in range(h):
        for x in range(w):
            nd = {}
            b = 1 << x
            for m, c in dp.items():
                if m & b:
                    nd[m & ~b] = nd.get(m & ~b, 0) + c; continue
                if y + 1 < h:
                    nd[m | b] = nd.get(m | b, 0) + c
                if x + 1 < w and not m & (b << 1):
                    nd[m | (b << 1)] = nd.get(m | (b << 1), 0) + c
            dp = nd
    return dp.get(0, 0)


# a random tiling, placed greedily with backtracking
grid = [[-1] * w for _ in range(h)]
doms = []


def place(i):
    if i == w * h:
        return True
    y, x = divmod(i, w)
    if grid[y][x] >= 0:
        return place(i + 1)
    opts = [(0, 1), (1, 0)]
    random.shuffle(opts)
    for dy, dx in opts:
        if y + dy < h and x + dx < w and grid[y + dy][x + dx] < 0:
            grid[y][x] = grid[y + dy][x + dx] = len(doms); doms.append((y, x, dy, dx))
            if place(i + 1):
                return True
            grid[y][x] = grid[y + dy][x + dx] = -1; doms.pop()
    return False


place(0)
s = SVG(480, 225)
# left: the state at cell (row 2, column 3)
def profile_at(cur):
    out = set()
    for (y, x, dy, dx) in doms:
        a, b = y * w + x, (y + dy) * w + (x + dx)
        if a < cur and b >= cur:
            out.add(b)
    return out


cur = max(range(w, w * h - w), key=lambda c: (len(profile_at(c)), -abs(c - w * h // 2)))
cy, cx = divmod(cur, w)
X0, Y0 = 20, 20
covered_from_above = profile_at(cur)
for y in range(h):
    for x in range(w):
        i = y * w + x
        fill = "#cccccc" if i < cur else ("#dde6ff" if i in covered_from_above else "none")
        s.rect(X0 + x * S, Y0 + y * S, S, S, stroke="#999999", fill=fill)
for (y, x, dy, dx) in doms:
    if y * w + x < cur:
        s.rect(X0 + x * S + 4, Y0 + y * S + 4, (dx + 1) * S - 8, (dy + 1) * S - 8, stroke="black", sw=1.2)
s.rect(X0 + cx * S, Y0 + cy * S, S, S, stroke="red", sw=2.5)
prof = "".join("1" if cur + j in covered_from_above else "0" for j in range(w))
s.text(X0 + w * S / 2, Y0 + h * S + 18, f"profile of the next {w} cells: {prof}", size=11, color="blue")
s.text(X0 + w * S / 2, Y0 + h * S + 34, "the only thing the rest of the board needs", size=11, color="gray")
# right: the finished tiling
X1 = 270
for (y, x, dy, dx) in doms:
    s.rect(X1 + x * S + 2, Y0 + y * S + 2, (dx + 1) * S - 4, (dy + 1) * S - 4, stroke="black", fill="#dde6ff" if dx else "#eeeeee", sw=1.2)
s.text(X1 + w * S / 2, Y0 + h * S + 18, f"one of the {tilings(w, h)} tilings of the 6 x 6 board", size=11, color="gray")
s.save("img/profile.svg")
print(prof, tilings(6, 6), tilings(8, 8))
