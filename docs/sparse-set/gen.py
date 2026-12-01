import sys
sys.path.insert(0, "../tools")
from svg import SVG

U = 10
CW, CH = 40, 30
X0 = 90
Y_SPARSE, Y_DENSE = 40, 150

# leftover values: whatever the memory happened to hold
JUNK_SPARSE = [3, 9, 0, 6, 1, 2, 8, 5, 0, 4]
JUNK_DENSE = [6, 3, 9, 4, 0, 8, 8, 1, 6, 3]


def state(members):
    dense, sparse = list(JUNK_DENSE), list(JUNK_SPARSE)
    n = 0
    for x in members:
        dense[n], sparse[x] = x, n
        n += 1
    return dense, sparse, n


def draw(fname, dense, sparse, n, arrows=(), red_cells=(), blue_cells=(), note=None, H=230):
    s = SVG(X0 + U * CW + 30, H)
    live_sparse = {dense[i] for i in range(n)}
    for row, y, arr, name in [("s", Y_SPARSE, sparse, "sparse"), ("d", Y_DENSE, dense, "dense")]:
        s.text(X0 - 12, y + CH / 2 + 5, name, anchor="end", italic=True)
        for i in range(U):
            live = (i in live_sparse) if row == "s" else (i < n)
            col = "red" if (row, i) in red_cells else "blue" if (row, i) in blue_cells else "black"
            s.rect(X0 + i * CW, y, CW, CH, stroke=col, sw=2 if col != "black" else 1, fill="white" if live else "#f2f2f2")
            txt_col = col if col != "black" else ("black" if live else "gray")
            s.text(X0 + i * CW + CW / 2, y + CH / 2 + 5, arr[i], color=txt_col)
            s.text(X0 + i * CW + CW / 2, (y - 6) if row == "s" else (y + CH + 15), i, size=11, color="gray")
    # n marker under dense
    nx = X0 + n * CW
    s.line(nx, Y_DENSE - 8, nx, Y_DENSE + CH + 26, color="black", dash=True, arrow=False)
    s.text(nx + 4, Y_DENSE + CH + 34, f"n = {n}", anchor="start", size=13)
    for a in arrows:
        # (i, color, dashed): dense[i] up to sparse[dense[i]]
        # (x, color, dashed, "down"): sparse[x] down to dense[sparse[x]]
        if len(a) == 4:
            x, color, dashed, _ = a
            i = sparse[x]
            s.line(X0 + x * CW + CW / 2, Y_SPARSE + CH + 2, X0 + i * CW + CW / 2, Y_DENSE - 2, color=color, dash=dashed)
        else:
            i, color, dashed = a
            x = dense[i]
            s.line(X0 + i * CW + CW / 2, Y_DENSE - 2, X0 + x * CW + CW / 2, Y_SPARSE + CH + 2, color=color, dash=dashed)
    if note:
        s.text(X0 - 60, H - 8, note[0], anchor="start", size=13, color=note[1])
    s.save(fname)


dense, sparse, n = state([7, 2, 5])
draw("img/layout.svg", dense, sparse, n, arrows=[(i, "blue", False) for i in range(n)])


# membership: 5 is in, 4 is not even though sparse[4] = 1 < n
draw("img/member.svg", dense, sparse, n,
     arrows=[(5, "blue", False, "down"), (4, "red", True, "down")],
     red_cells={("s", 4), ("d", sparse[4])}, blue_cells={("s", 5), ("d", sparse[5])},
     H=230)

# delete 7: move the last member (5) into slot 0
i, last = sparse[7], dense[n - 1]
d2, s2 = list(dense), list(sparse)
d2[i], s2[last] = last, i
draw("img/delete.svg", d2, s2, n - 1, arrows=[(k, "blue" if k == i else "black", False) for k in range(n - 1)],
     blue_cells={("d", i), ("s", last)})

# clear: n = 0, nothing else touched
draw("img/clear.svg", d2, s2, 0)
print("dense", dense, "sparse", sparse, "after delete", d2, s2)
