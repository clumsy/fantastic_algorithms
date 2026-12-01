import sys
sys.path.insert(0, "../tools")
from svg import SVG
from hashes import hash32

W, D = 8, 3
ITEMS = [("apple", 6), ("kiwi", 4), ("fig", 3), ("plum", 2), ("lime", 1), ("pear", 1), ("date", 1)]
CW, CH = 40, 34
X0, Y0 = 70, 40


def cells(x):
    return [hash32(x, 0x9E3779B9 * (r + 1)) % W for r in range(D)]


def grid(fname, rows, hl=None, color="red", arrows_from=None, note=None, H=None):
    H = H or Y0 + D * CH + 70
    s = SVG(X0 + W * CW + 150, H)
    for c in range(W):
        s.text(X0 + c * CW + CW / 2, Y0 - 8, c, size=11, color="gray")
    for r in range(D):
        s.text(X0 - 12, Y0 + r * CH + CH / 2 + 5, f"h{r + 1}", anchor="end", italic=True)
        for c in range(W):
            on = hl is not None and hl[r] == c
            s.rect(X0 + c * CW, Y0 + r * CH, CW, CH, stroke=color if on else "black", sw=2 if on else 1)
            s.text(X0 + c * CW + CW / 2, Y0 + r * CH + CH / 2 + 5, rows[r][c], color=color if on else ("black" if rows[r][c] else "gray"))
    if note:
        for k, line in enumerate(note):
            s.text(X0 + W * CW + 16, Y0 + 18 + k * 20, line, anchor="start", size=13, color=color)
    return s


rows = [[0] * W for _ in range(D)]
grid("img/empty.svg", rows, H=Y0 + D * CH + 10).save("img/empty.svg")

# after all items
for x, c in ITEMS:
    for r, col in enumerate(cells(x)):
        rows[r][col] += c
true = dict(ITEMS)

# adding apple (6): one cell per row
apple_rows = [[0] * W for _ in range(D)]
for r, col in enumerate(cells("apple")):
    apple_rows[r][col] = 6
grid("img/add.svg", apple_rows, hl=cells("apple"), color="blue",
     note=["add(apple, 6):", "one counter per row"], H=Y0 + D * CH + 10).save("img/add.svg")

# query: exact item and overestimated item
for x, fname, col in [("kiwi", "img/query-kiwi.svg", "blue"), ("pear", "img/query-pear.svg", "red")]:
    vals = [rows[r][c] for r, c in enumerate(cells(x))]
    est = min(vals)
    note = [f"{x}: min({', '.join(map(str, vals))}) = {est}", f"true count {true[x]}"]
    grid(fname, rows, hl=cells(x), color=col, note=note, H=Y0 + D * CH + 10).save(fname)
    print(x, cells(x), vals, "est", est, "true", true[x])
print("rows", rows)
for x, c in ITEMS:
    print(x, c, min(rows[r][k] for r, k in enumerate(cells(x))))
