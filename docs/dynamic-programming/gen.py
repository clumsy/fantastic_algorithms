import sys
sys.path.insert(0, "../tools")
from svg import SVG
import dp

CELL = 34


def cell(s, x, y, v, col="black", w=CELL, h=CELL, fill="none", size=14, sw=None):
    s.rect(x, y, w, h, stroke=col, fill=fill, sw=sw or (2 if col != "black" else 1))
    s.text(x + w / 2, y + h / 2 + 5, v, color=col if col != "black" else "black", size=size)


# House Robber: houses on top, dp row below with the two choices for one cell
nums = [2, 7, 9, 3, 1]
best, table = dp.rob(nums)
X0 = 90
s = SVG(X0 + CELL * (len(nums) + 1) + 30, 170)
s.text(X0 - 10, 37, "nums", anchor="end", italic=True)
s.text(X0 - 10, 127, "dp", anchor="end", italic=True)
for i, v in enumerate(nums):
    cell(s, X0 + (i + 1) * CELL, 15, v, col="red" if i == 2 else "black")
for i, v in enumerate(table):
    cell(s, X0 + i * CELL, 105, v, col="blue" if i == 3 else "black")
    s.text(X0 + i * CELL + CELL / 2, 158, i, size=11, color="gray")
# dp[3] = max(dp[2], dp[1] + nums[2])
cx = lambda i: X0 + i * CELL + CELL / 2
s.path(f"M{cx(2)},{105} C{cx(2)},{85} {cx(3) - 6},{85} {cx(3) - 6},{103}", color="gray", dash=True)
s.path(f"M{cx(1)},{139} C{cx(1)},{160} {cx(3)},{160} {cx(3)},{141}", color="red")
s.line(cx(3), 49, cx(3), 103, color="red")
s.save("img/rob.svg")
print("rob", best, table)

# LIS with predecessor arcs, optimal chain in red
nums = [10, 9, 2, 5, 3, 7, 101, 18]
best, d, prev = dp.lis(nums)
end = max(range(len(nums)), key=lambda i: d[i])
chain = []
while end != -1:
    chain.append(end)
    end = prev[end]
s = SVG(X0 + (CELL + 8) * len(nums) + 20, 150)
s.text(X0 - 10, 77, "nums", anchor="end", italic=True)
s.text(X0 - 10, 127, "dp", anchor="end", italic=True)
for i, v in enumerate(nums):
    on = i in chain
    cell(s, X0 + i * (CELL + 8), 55, v, col="red" if on else "black")
    cell(s, X0 + i * (CELL + 8), 105, d[i], col="red" if on else "black")
cx = lambda i: X0 + i * (CELL + 8) + CELL / 2
for i, p in enumerate(prev):
    if p != -1:
        on = i in chain and p in chain
        h = 12 + (i - p) * 7
        s.path(f"M{cx(p)},55 C{cx(p)},{55 - h} {cx(i)},{55 - h} {cx(i)},53",
               color="red" if on else "gray", dash=not on)
s.save("img/lis.svg")
print("lis", best, d, prev, "chain", [nums[i] for i in reversed(chain)])

# Minimum path sum grid: values, dp, path
g = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
best, t = dp.min_path_sum(g)
r, c, path = 2, 2, {(2, 2)}
while (r, c) != (0, 0):
    if r and (not c or t[r - 1][c] <= t[r][c - 1]):
        r -= 1
    else:
        c -= 1
    path.add((r, c))
C2 = 50
s = SVG(2 * 3 * C2 + 100, 3 * C2 + 56)
def pred(rr, cc):                            # the neighbour each dp value came from
    if rr == 0: return (0, cc - 1)
    if cc == 0: return (rr - 1, 0)
    return (rr - 1, cc) if t[rr - 1][cc] <= t[rr][cc - 1] else (rr, cc - 1)


def arrow(s, x0, a, b, col):                 # from cell a to cell b, between their edges
    (r1, c1), (r2, c2) = a, b
    ax, ay = x0 + c1 * C2 + C2 / 2, 28 + r1 * C2 + C2 / 2
    bx, by = x0 + c2 * C2 + C2 / 2, 28 + r2 * C2 + C2 / 2
    dx, dy = (bx - ax) / C2, (by - ay) / C2
    s.line(ax + dx * 12, ay + dy * 12, bx - dx * 12, by - dy * 12, color=col, sw=1.5 if col == "red" else 1)


for panel, (title, data) in enumerate([("grid", g), ("dp", t)]):
    x0 = 20 + panel * (3 * C2 + 60)
    s.text(x0 + 1.5 * C2, 18, title, italic=True)
    for rr in range(3):
        for cc in range(3):
            col = "red" if (rr, cc) in path else "black"
            cell(s, x0 + cc * C2, 28 + rr * C2, data[rr][cc], col=col, w=C2, h=C2)
    for rr in range(3):
        for cc in range(3):
            if (rr, cc) == (0, 0): continue
            on = (rr, cc) in path and pred(rr, cc) in path
            if panel == 0 and not on: continue    # grid: just the moves of the best path
            arrow(s, x0, pred(rr, cc), (rr, cc), "red" if on else "gray")
s.text(20, 3 * C2 + 46, "arrows in dp: where each minimum came from", anchor="start", size=12, color="gray")
s.save("img/grid.svg")
print("grid", best, t)

# Edit distance horse -> ros with path
a, b = "horse", "ros"
dist, t, path, ops = dp.edit_distance(a, b)
on = set(path)
X0, Y0 = 60, 50
s = SVG(X0 + CELL * (len(b) + 1) + 30, Y0 + CELL * (len(a) + 1) + 20)
for j, ch in enumerate(" " + b):
    s.text(X0 + j * CELL + CELL / 2, Y0 - 10, ch if j else "ε", italic=True)
for i, ch in enumerate(" " + a):
    s.text(X0 - 12, Y0 + i * CELL + CELL / 2 + 5, ch if i else "ε", italic=True)
    for j in range(len(b) + 1):
        cell(s, X0 + j * CELL, Y0 + i * CELL, t[i][j], col="red" if (i, j) in on else "black")
s.save("img/edit.svg")
print("edit", dist, "ops", ops)

# 0/1 knapsack: why capacity goes downwards. Item 2, dp before = only 0 reachable.
cap = 4
X0 = 120
s = SVG(X0 + CELL * (cap + 1) + 40, 190)
rows = [("before", [True, False, False, False, False], set(), set()),
        ("upwards", [True, False, True, False, True], {2, 4}, {4}),
        ("downwards", [True, False, True, False, False], {2}, set())]
for r, (label, vals, changed, wrong) in enumerate(rows):
    y = 20 + r * 55
    s.text(X0 - 12, y + CELL / 2 + 5, label, anchor="end", italic=True)
    for k, v in enumerate(vals):
        col = "red" if k in wrong else "blue" if k in changed else "black"
        cell(s, X0 + k * CELL, y, "T" if v else "F", col=col)
        if r == 0:
            s.text(X0 + k * CELL + CELL / 2, y - 4, k, size=11, color="gray")
# arrows on the "upwards" row: 0 -> 2 and 2 -> 4
y = 20 + 55
for frm, to, col in [(0, 2, "blue"), (2, 4, "red")]:
    x1, x2 = X0 + frm * CELL + CELL / 2, X0 + to * CELL + CELL / 2
    s.path(f"M{x1},{y + CELL} C{x1},{y + CELL + 16} {x2},{y + CELL + 16} {x2},{y + CELL + 2}", color=col)
s.save("img/knapsack.svg")

# Interval DP: longest palindromic subsequence of bbbab, filled by length
w = "bbbab"
best, t = dp.longest_pal_subseq(w)
n = len(w)
X0, Y0 = 50, 40
s = SVG(X0 + CELL * n + 40, Y0 + CELL * n + 20)
for j, ch in enumerate(w):
    s.text(X0 + j * CELL + CELL / 2, Y0 - 10, f"{ch}", italic=True)
    s.text(X0 - 12, Y0 + j * CELL + CELL / 2 + 5, f"{ch}", italic=True)
for i in range(n):
    for j in range(n):
        if j < i:
            s.rect(X0 + j * CELL, Y0 + i * CELL, CELL, CELL, stroke="#dddddd", fill="#f6f6f6")
            continue
        col = "red" if (i, j) == (0, n - 1) else "blue" if (i, j) == (1, n - 2) else "black"
        cell(s, X0 + j * CELL, Y0 + i * CELL, t[i][j], col=col)
s.save("img/interval.svg")
print("lps", best, t)
