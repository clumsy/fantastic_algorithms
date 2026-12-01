import sys
sys.path.insert(0, "../tools")
from svg import SVG

NAMES = "ABCD"
P = [0.1, 0.4, 0.3, 0.2]
N = len(P)
COLW, UNIT = 70, 110       # column width, pixels per unit height
X0 = 40
GREY = "#dddddd"


def vose(p):
    """Same pop order as the demo's buildAlias, recording every state."""
    n = len(p)
    scaled = [v * n / sum(p) for v in p]
    prob, alias = [None] * n, [None] * n
    small = [i for i in range(n) if scaled[i] < 1]
    large = [i for i in range(n) if scaled[i] >= 1]
    states = [(list(scaled), list(prob), list(alias), None)]
    while small and large:
        s, l = small.pop(), large.pop()
        prob[s], alias[s] = scaled[s], l
        scaled[l] += scaled[s] - 1
        (small if scaled[l] < 1 else large).append(l)
        states.append((list(scaled), list(prob), list(alias), (s, l)))
    for i in range(n):
        if prob[i] is None:
            prob[i] = 1.0
    return prob, alias, states


def column(s, x, base, segs, unit=UNIT, w=COLW):
    """segs: list of (height, label, fill, stroke) stacked bottom-up."""
    y = base
    for h, label, fill, stroke in segs:
        if h <= 1e-9:
            continue
        s.rect(x, y - h * unit, w, h * unit, stroke=stroke, fill=fill, sw=2 if stroke != "black" else 1)
        if h * unit > 14:
            s.text(x + w / 2, y - h * unit / 2 + 5, label, color=stroke if stroke != "black" else "black")
        y -= h * unit


def axis_line(s, x1, x2, base, unit=UNIT, label=True):
    s.line(x1, base - unit, x2, base - unit, color="red", dash=True, arrow=False)
    if label:
        s.text(x2 + 4, base - unit + 4, "1", color="red", anchor="start", size=13)
    s.line(x1, base, x2, base, arrow=False)


prob, alias, states = vose(P)

# 1. the distribution, scaled by n
H = 240
s = SVG(X0 * 2 + N * (COLW + 20) + 20, H)
base = H - 40
for i, p in enumerate(P):
    x = X0 + i * (COLW + 20)
    column(s, x, base, [(p * N, NAMES[i], "none", "black")])
    s.text(x + COLW / 2, base + 18, f"{p:g} × 4 = {p * N:g}", size=13)
axis_line(s, X0 - 10, X0 + N * (COLW + 20) - 10, base)
s.save("img/bars.svg")

# 2. construction, one panel per pairing
unit, w, gap, panel = 70, 34, 6, 4 * 34 + 3 * 6 + 40
H = 200
s = SVG(20 + len(states) * panel, H)
base = H - 40
titles = ["start"] + [f"step {k}" for k in range(1, len(states))]
for k, (scaled, pr, al, move) in enumerate(states):
    px = 20 + k * panel
    for i in range(N):
        x = px + i * (w + gap)
        if pr[i] is not None:                       # finished column: own part + alias part
            own_col = "blue" if move and move[0] == i else "black"
            alias_col = "red" if move and move[0] == i else "black"
            segs = [(pr[i], NAMES[i], "none", own_col)]
            if al[i] is not None:
                segs.append((1 - pr[i], NAMES[al[i]], GREY, alias_col))
            column(s, x, base, segs, unit=unit, w=w)
        else:                                       # still a single bar of its current height
            col = "red" if move and move[1] == i else "black"
            column(s, x, base, [(scaled[i], NAMES[i], "none", col)], unit=unit, w=w)
        s.text(x + w / 2, base + 16, NAMES[i], size=12)
    axis_line(s, px - 4, px + N * (w + gap) - gap + 4, base, unit=unit, label=False)
    s.text(px + (N * (w + gap) - gap) / 2, base + 34, titles[k], size=13, italic=True)
s.save("img/steps.svg")

# 3. final table with a dart
H = 200
s = SVG(X0 * 2 + N * COLW + 190, H)
base = H - 70
for i in range(N):
    x = X0 + i * COLW
    segs = [(prob[i], NAMES[i], "none", "black")]
    if alias[i] is not None:
        segs.append((1 - prob[i], NAMES[alias[i]], GREY, "black"))
    column(s, x, base, segs)
    s.text(x + COLW / 2, base + 18, f"prob = {prob[i]:g}", size=12)
    s.text(x + COLW / 2, base + 34, f"alias = {NAMES[alias[i]] if alias[i] is not None else '–'}", size=12)
s.line(X0 - 6, base, X0 + N * COLW + 6, base, arrow=False)
# dart: column 2 (C), height 0.7 -> above prob 0.4 -> returns alias B
dx, dy = X0 + 2 * COLW + COLW * 0.62, base - 0.7 * UNIT
tx, ty = X0 + N * COLW + 24, dy + 4
s.line(tx - 6, dy, dx + 6, dy, color="red")
s.circle(dx, dy, 3.5, stroke="red", fill="red")
s.text(tx, ty - 8, "column 2, u = 0.7 > 0.4", anchor="start", color="red", size=13)
s.text(tx, ty + 9, "returns B", anchor="start", color="red", size=13)
s.save("img/table.svg")

print("prob", prob, "alias", [NAMES[a] if a is not None else None for a in alias])
for st in states[1:]:
    print("move", NAMES[st[3][0]], "<-", NAMES[st[3][1]])
