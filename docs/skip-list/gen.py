import sys
sys.path.insert(0, "../tools")
from svg import SVG

KEYS = [3, 6, 7, 9, 12, 17, 19, 21, 25, 26]
HEIGHTS = [2, 1, 1, 4, 1, 2, 3, 1, 2, 1]  # same tower heights the demo can reproduce
CW, CH, GAP = 30, 22, 26                  # cell width/height, gap between towers
X0, TOP = 20, 16


def draw(fname, keys, heights, maxh=None, red=(), red_down=(), blue_nodes=(), blue_cells=(), blue_links=(), note=None):
    maxh = maxh or max(heights)
    cols = ["head"] + keys + ["nil"]
    hs = [maxh] + heights + [maxh]
    W = X0 * 2 + len(cols) * CW + (len(cols) - 1) * GAP
    H = TOP + maxh * CH + 44 + (18 if note else 0)
    s = SVG(W, H)
    base = TOP + maxh * CH  # bottom of the towers
    x = lambda c: X0 + c * (CW + GAP)
    y = lambda l: base - (l + 1) * CH  # top of the cell at level l (0-based)

    for c, (k, h) in enumerate(zip(cols, hs)):
        blue = k in blue_nodes
        for l in range(h):
            col = "blue" if blue or (k, l) in blue_cells else "black"
            s.rect(x(c), y(l), CW, CH, stroke=col, sw=2 if col == "blue" else 1,
                   fill="#eeeeee" if c in (0, len(cols) - 1) else "none")
        label = "∅" if k == "nil" else k
        s.text(x(c) + CW / 2, base + 18, label, size=13 if c in (0, len(cols) - 1) else 15,
               italic=c in (0, len(cols) - 1), color="blue" if blue else "black")

    # forward pointers: from each tower at level l to the next tower tall enough
    for c in range(len(cols) - 1):
        for l in range(hs[c]):
            d = next(d for d in range(c + 1, len(cols)) if hs[d] > l)
            a, b = cols[c], cols[d]
            col = "red" if (a, b, l) in red else "blue" if (a, b, l) in blue_links else "black"
            s.line(x(c) + CW - 6, y(l) + CH / 2, x(d) - 1, y(l) + CH / 2, color=col, sw=2 if col != "black" else 1)
            s.circle(x(c) + CW - 6, y(l) + CH / 2, 2.2, stroke=col, fill=col if col != "black" else "black")

    for k, l in red_down:  # drop from level l to l-1 inside tower k
        c = cols.index(k)
        s.line(x(c) + CW / 2 - 6, y(l) + CH - 4, x(c) + CW / 2 - 6, y(l - 1) + CH / 2 + 4, color="red", sw=2)
    if note:
        s.text(X0, H - 8, note, anchor="start", size=13, color="red")
    s.save(fname)


draw("img/linked.svg", KEYS, [1] * len(KEYS))

perfect = [1 + ((i & -i).bit_length() - 1) for i in range(1, len(KEYS) + 1)]
draw("img/perfect.svg", KEYS, perfect)

draw("img/random.svg", KEYS, HEIGHTS)

draw("img/search.svg", KEYS, HEIGHTS,
     red={("head", 9, 3), (9, 19, 2), (19, 21, 0)},
     red_down={(9, 3), (19, 2), (19, 1)})

# insert 20 with height 2 between 19 and 21
k2 = KEYS[:7] + [20] + KEYS[7:]
h2 = HEIGHTS[:7] + [2] + HEIGHTS[7:]
draw("img/insert.svg", k2, h2,
     blue_nodes={20}, blue_cells={(19, 0), (19, 1)},
     blue_links={(19, 20, 0), (19, 20, 1), (20, 21, 0), (20, 25, 1)})
print("perfect heights", perfect)
