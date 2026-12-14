"""Margin cues, the detailed kind: pictures that carry the post's own example, with labelled values, highlights and
arrows, so the drawing shows the mechanism and the caption only names it. A post listed here gets these cues in place of
all its others. Labels are short (a value, a name, an index) and at least 12 units, which margin.py checks.
"""
import math
from cuelib import svg, T, L, R, C, P, ARROWS, W

B, Rd, G, O, Gy = "blue", "red", "darkgreen", "darkorange", "gray"
LB, LR, LG = "#dde6ff", "#ffe5e5", "#dff2dd"


def node(x, y, text, stroke="black", fill="white", r=12, size=13, sub=None, subcol=Gy):
    out = C(x, y, r, fill=fill, stroke=stroke, sw=1.8 if stroke != "black" else 1.2) + T(x, y + size * 0.36, text, size=size, color=stroke if stroke != "black" else None)
    if sub is not None:
        out += T(x, y - r - 4, sub, size=12, color=subcol)
    return out


def edge(x1, y1, x2, y2, r=12, color="black", w=1.2, label=None, dash=False, arrow=False, lcol=Gy, off=9):
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    out = L(x1 + ux * r, y1 + uy * r, x2 - ux * (r + (2 if arrow else 0)), y2 - uy * (r + (2 if arrow else 0)), color=color, w=w, dash=dash, arrow=arrow)
    if label is not None:
        out += T((x1 + x2) / 2 - uy * off, (y1 + y2) / 2 + ux * off + 4, label, size=12, color=lcol)
    return out


def boxes(x0, y, items, w=22, h=22, hi=None, fills=None, size=13, sub=None, subcol=Gy, mono=True):
    """a row of labelled cells starting at x0; hi: index -> stroke colour, fills: index -> fill, sub: labels below"""
    hi, fills, out = hi or {}, fills or {}, []
    for i, s in enumerate(items):
        if s is None:
            continue
        col = hi.get(i)
        out.append(R(x0 + i * w, y, w, h, fill=fills.get(i, "white"), stroke=col or "#999999", sw=1.8 if col else 0.8))
        out.append(T(x0 + i * w + w / 2, y + h / 2 + size * 0.36, s, size=size, color=col, mono=mono))
        if sub and i < len(sub) and sub[i] is not None:
            out.append(T(x0 + i * w + w / 2, y + h + 13, sub[i], size=12, color=subcol))
    return "".join(out)


def arc(x1, x2, y, h=14, color=B, up=True):
    k = -1 if up else 1
    return f'<path d="M{x1:.1f},{y:.1f} C{x1:.1f},{y + k * h:.1f} {x2:.1f},{y + k * h:.1f} {x2:.1f},{y:.1f}" fill="none" stroke="{color}" stroke-width="1.5"/>'


# ---------------------------------------------------------------- Dijkstra
def dijkstra_intuition():
    # s(0) -2- a(2) -4- u(5 via b?) ; s -3- b(3); b -2- u; a -5- c ; settled: s, a, b; next: u at 5
    pos = {"s": (24, 60), "a": (90, 22), "b": (90, 98), "u": (156, 60), "c": (200, 22)}
    out = [edge(*pos["s"], *pos["a"], label="2"), edge(*pos["s"], *pos["b"], label="3", off=-9),
           edge(*pos["a"], *pos["u"], label="4"), edge(*pos["b"], *pos["u"], label="2", off=-9, color=B, w=2),
           edge(*pos["a"], *pos["c"], label="5"), edge(*pos["u"], *pos["c"], label="4", off=-9)]
    dist = {"s": "0", "a": "2", "b": "3", "u": "5", "c": "7"}
    for k, (x, y) in pos.items():
        st = B if k in "sab" else Rd if k == "u" else "black"
        fl = LB if k in "sab" else LR if k == "u" else "white"
        out.append(node(x, y, dist[k], stroke=st, fill=fl))
    out.append(T(30, 120, "settled", size=12, color=B, anchor="start")); out.append(T(156, 92, "next", size=12, color=Rd))
    return svg(ARROWS + "".join(out), 128)


def dijkstra_why():
    # shaded settled set {s, a}; u at 5 is the smallest outside; a path to u via x leaves the set at x with d(x) = 6
    out = [f'<ellipse cx="62" cy="50" rx="58" ry="38" fill="{LB}" stroke="{B}" stroke-width="1" stroke-dasharray="4 3"/>']
    pos = {"s": (30, 50), "a": (88, 30), "u": (178, 30), "x": (150, 92)}
    out += [edge(*pos["s"], *pos["a"], label="2"), edge(*pos["a"], *pos["u"], label="3", color=B, w=2),
            edge(*pos["s"], *pos["x"], label="6", off=-9, dash=True, color=Gy), edge(*pos["x"], *pos["u"], label="≥0", off=-10, dash=True, color=Gy)]
    for k, t, st in (("s", "0", B), ("a", "2", B), ("u", "5", Rd), ("x", "6", "black")):
        out.append(node(*pos[k], t, stroke=st, fill=LR if k == "u" else LB if st == B else "white"))
    out.append(T(194, 34, "u", size=13, color=Rd, anchor="start")); out.append(T(150, 120, "x", size=12, color=Gy))
    return svg(ARROWS + "".join(out), 128)


def dijkstra_heap():
    # a min-heap of tentative distances; the root is popped
    pos = [(110, 18), (60, 56), (160, 56), (32, 94), (88, 94), (132, 94), (188, 94)]
    vals = ["5", "7", "6", "9", "8", "12", "7"]
    out = [edge(*pos[p], *pos[c], color="#999999") for c, p in ((1, 0), (2, 0), (3, 1), (4, 1), (5, 2), (6, 2))]
    for i, (x, y) in enumerate(pos):
        out.append(node(x, y, vals[i], stroke=Rd if i == 0 else "black", fill=LR if i == 0 else "white"))
    out.append(T(150, 22, "pop: u", size=12, color=Rd, anchor="start"))
    return svg("".join(out), 112)


def dijkstra_01():
    # 0-1 BFS: the deque; a 0-edge goes to the front, a 1-edge to the back
    out = [boxes(22, 34, ["2", "2", "3", "3"], w=44, fills={0: LB, 1: LB, 2: "white", 3: "white"}, sub=["a", "b", "c", "d"])]
    out.append(L(30, 14, 40, 30, color=B, w=1.6, arrow=True)); out.append(T(26, 12, "0-edge", size=12, color=B, anchor="start"))
    out.append(L(196, 14, 188, 30, color=O, w=1.6, arrow=True)); out.append(T(200, 12, "1-edge", size=12, color=O, anchor="end"))
    out.append(T(22, 88, "front", size=12, color=Gy, anchor="start")); out.append(T(198, 88, "back", size=12, color=Gy, anchor="end"))
    return svg(ARROWS + "".join(out), 96)


# ---------------------------------------------------------------- binary heap
def heap_intuition():
    pos = [(110, 18), (60, 56), (160, 56), (32, 94), (88, 94), (132, 94), (188, 94)]
    vals = ["1", "3", "2", "7", "4", "9", "5"]
    out = [edge(*pos[p], *pos[c], color="#999999") for c, p in ((1, 0), (2, 0), (3, 1), (4, 1), (5, 2), (6, 2))]
    for i, (x, y) in enumerate(pos):
        out.append(node(x, y, vals[i], stroke=B if i == 0 else "black", fill=LB if i == 0 else "white"))
    out.append(T(82, 36, "≤", size=13, color=Gy)); out.append(T(138, 36, "≤", size=13, color=Gy))
    return svg("".join(out), 112)


def heap_array():
    pos = [(110, 16), (60, 50), (160, 50), (32, 84), (88, 84), (132, 84), (188, 84)]
    vals = ["1", "3", "2", "7", "4", "9", "5"]
    col = {1: B, 3: Rd, 4: Rd}
    out = [edge(*pos[p], *pos[c], r=11, color=Rd if c in (3, 4) else "#999999", w=1.8 if c in (3, 4) else 1.2) for c, p in ((1, 0), (2, 0), (3, 1), (4, 1), (5, 2), (6, 2))]
    for i, (x, y) in enumerate(pos):
        out.append(node(x, y, vals[i], r=11, stroke=col.get(i, "black"), fill=LB if i == 1 else LR if i in (3, 4) else "white"))
        right = i == 0 or i % 2 == 0
        out.append(T(x + 14 if right else x - 14, y - 6, str(i), size=12, color=Gy, anchor="start" if right else "end"))
    out.append(boxes(33, 112, vals, w=22, hi=col, fills={1: LB, 3: LR, 4: LR}, sub=[str(i) for i in range(7)]))
    out.append(arc(33 + 22 * 1.5, 33 + 22 * 3.5, 112, h=12, color=Rd)); out.append(arc(33 + 22 * 1.5, 33 + 22 * 4.5, 112, h=18, color=Rd))
    return svg("".join(out), 152)


def heap_build():
    # levels of a heap of 15: how many nodes, and how far each can sift down
    rows = [("1 node", 3), ("2 nodes", 2), ("4 nodes", 1), ("8 nodes", 0)]
    out = []
    for k, (lab, d) in enumerate(rows):
        y = 10 + k * 26; n = 2 ** k; w = 120 / n
        for j in range(n):
            out.append(R(14 + j * w + 1, y, w - 2, 18, fill=LB if d else "#eeeeee", stroke=B if d else "#999999", sw=1))
        out.append(T(142, y + 14, lab, size=12, color=Gy, anchor="start"))
        out.append(T(204, y + 14, f"×{d}", size=12, color=Rd if d else Gy, anchor="end"))
    out.append(T(204, 122, "≤ 11 swaps", size=12, color=Rd, anchor="end"))
    return svg("".join(out), 128)


# ---------------------------------------------------------------- KMP
def kmp_intuition():
    text = list("abababca"); w = 24; x0 = 14
    out = [boxes(x0, 8, text, w=w, sub=None)]
    out.append(boxes(x0, 40, list("ababc"), w=w, hi={4: Rd}, fills={0: LB, 1: LB, 2: LB, 3: LB, 4: LR}))
    out.append(boxes(x0 + 2 * w, 82, list("ababc"), w=w, hi={0: B, 1: B, 2: G}, fills={0: LB, 1: LB, 2: LG}))
    out.append(T(x0 + 4 * w + w / 2, 76, "✗", size=13, color=Rd))
    out.append(L(x0 + 4.5 * w, 64, x0 + 4.5 * w, 80, color=Gy, w=1, dash=True))
    out.append(T(206, 56, "i = 4", size=12, color=Rd, anchor="end")); out.append(T(206, 112, "shift 2", size=12, color=B, anchor="end"))
    return svg(ARROWS + "".join(out), 118)


def kmp_pi():
    pat = list("ababaca"); pi = ["0", "0", "1", "2", "3", "0", "1"]; w = 26; x0 = 19
    out = [boxes(x0, 26, pat, w=w, hi={4: B}, fills={0: LG, 1: LG, 2: LG, 4: LB}),
           boxes(x0, 52, pi, w=w, hi={4: B}, fills={4: LB}, size=12)]
    out.append(arc(x0 + 0.5 * w, x0 + 2.5 * w, 26, h=14, color=G)); out.append(arc(x0 + 2.5 * w, x0 + 4.5 * w, 26, h=14, color=G))
    out.append(T(x0 - 6, 41, "P", size=12, color=Gy, anchor="end")); out.append(T(x0 - 6, 67, "π", size=12, color=Gy, anchor="end"))
    out.append(T(110, 96, "aba = aba", size=12, color=G))
    return svg("".join(out), 104)


# ---------------------------------------------------------------- Chinese remainder
def crt_grid():
    # the numbers 0..14 placed by (x mod 3, x mod 5): every cell gets exactly one
    w, h, x0, y0 = 30, 24, 50, 22
    out = []
    for c in range(5): out.append(T(x0 + c * w + w / 2, 16, str(c), size=12, color=Gy))
    for r in range(3): out.append(T(x0 - 8, y0 + r * h + 16, str(r), size=12, color=Gy, anchor="end"))
    out.append(T(x0 + 2.5 * w, 110, "x mod 5", size=12, color=Gy))
    out.append(f'<text x="18" y="{y0 + 1.5 * h:.0f}" font-size="12" text-anchor="middle" fill="gray" transform="rotate(-90 18 {y0 + 1.5 * h:.0f})">x mod 3</text>')
    for x in range(15):
        r, c = x % 3, x % 5
        hi = x == 8
        out.append(R(x0 + c * w, y0 + r * h, w, h, fill=LR if hi else "white", stroke=Rd if hi else "#999999", sw=1.6 if hi else 0.8))
        out.append(T(x0 + c * w + w / 2, y0 + r * h + 16, str(x), size=12, color=Rd if hi else None))
    return svg("".join(out), 116)


def crt_basis():
    # moduli 3, 5, 7: e1 = 70, e2 = 21, e3 = 15, with their remainders
    w, h, x0, y0 = 40, 22, 82, 20
    out = []
    for c, m in enumerate(("mod 3", "mod 5", "mod 7")): out.append(T(x0 + c * w + w / 2, 14, m, size=12, color=Gy))
    for r, (name, val) in enumerate((("e₁", "70"), ("e₂", "21"), ("e₃", "15"))):
        out.append(T(14, y0 + r * h + 15, name, size=12, color=B, anchor="start")); out.append(T(74, y0 + r * h + 15, val, size=12, anchor="end"))
        for c in range(3):
            one = r == c
            out.append(R(x0 + c * w, y0 + r * h, w, h, fill=LB if one else "white", stroke=B if one else "#999999", sw=1.6 if one else 0.8))
            out.append(T(x0 + c * w + w / 2, y0 + r * h + 15, "1" if one else "0", size=12, color=B if one else Gy))
    return svg("".join(out), 90)


CUES = {
"dijkstra": [
    ("intuition", dijkstra_intuition(), "Settle the nearest unsettled vertex; nothing can reach it more cheaply."),
    ("why-it-works", dijkstra_why(), "Any other path to $u$ leaves the settled set at a vertex already as far as $u$.", "Suppose"),
    ("the-priority-queue", dijkstra_heap(), "A heap pops the smallest tentative distance in $O(\\log V)$."),
    ("the-priority-queue", dijkstra_01(), "Weights $0$ and $1$: a deque replaces the heap.", "Special cases are faster"),
],
"binary-heap": [
    ("intuition", heap_intuition(), "Every parent is at most its children, so the minimum is the root."),
    ("the-array-layout", heap_array(), "Node $i$ has children $2i + 1$ and $2i + 2$: no pointers needed.", "Fill a binary tree level by level"),
    ("building-a-heap-in-linear-time", heap_build(), "Half the nodes cannot move at all; building is $O(n)$.", "Floyd's method"),
],
"kmp": [
    ("intuition", kmp_intuition(), "On a mismatch, slide the pattern to its longest border; the text is never reread."),
    ("computing-pi", kmp_pi(), "$\\pi[i]$: the longest proper border of the first $i + 1$ characters.", "The prefix function is computed"),
],
"chinese-remainder": [
    ("intuition", crt_grid(), "Each pair of remainders mod $3$ and mod $5$ belongs to exactly one $x < 15$."),
    ("gausss-formula", crt_basis(), "$x = \\sum r_i e_i$, where $e_i$ is $1$ mod $m_i$ and $0$ mod the rest.", "the product of all the other moduli"),
],
}
