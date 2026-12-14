"""Detailed margin cues, part R4: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Kahan
def kahan_crumbs():
    w = 16; out = []
    out.append(lab(46, 21, "sum", anchor="end")); out.append(boxes(52, 8, list("1.0000000"), w=w, h=20, size=12))
    out.append(lab(46, 49, "+ x", anchor="end")); out.append(boxes(52, 36, list("0.0000000"), w=w, h=20, size=12))
    out.append(boxes(52 + 9 * w + 4, 36, ["1"], w=w, h=20, size=12, hi={0: Rd}))
    out.append(L(52, 62, 52 + 9 * w, 62, color=Gy, w=1))
    out.append(lab(46, 83, "new", anchor="end")); out.append(boxes(52, 70, list("1.0000000"), w=w, h=20, size=12))
    out.append(boxes(52 + 9 * w + 4, 70, ["1"], w=w, h=20, size=12, hi={0: Rd}))
    out.append(lab(52 + 9.5 * w + 4, 106, "c", Rd))
    return pic(*out, h=110)


def kahan_neumaier():
    out = [boxes(rowx(4, 44), 2, ["1", "10¹⁰⁰", "1", "−10¹⁰⁰"], w=44, h=22, size=12, mono=False)]
    rows_ = [("naive", "0", Gy), ("Kahan", "0", Rd), ("Neumaier", "2", B)]
    for k, (n, v, c) in enumerate(rows_):
        y = 30 + k * 24
        out.append(lab(84, y + 15, n, c, anchor="end")); out.append(boxes(92, y, [v], w=30, h=20, hi={0: c}))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Bresenham
def bres_line():
    x1, y1 = 8, 3
    dx, dy = x1, y1; err = 2 * dy - dx; y = 0; px = []
    errs = []
    for x in range(0, x1 + 1):
        px.append((x, y)); errs.append(err)
        if err > 0:
            y += 1; err -= 2 * dx
        err += 2 * dy
    s = 22; ox, oy = 12, 92
    out = []
    for x, yy in px:
        out.append(R(ox + x * s, oy - (yy + 1) * s, s, s, fill=LB, stroke=B, sw=1))
    out.append(L(ox + s / 2, oy - s / 2, ox + (x1 + 0.5) * s, oy - (y1 + 0.5) * s, color=Rd, w=1.6))
    for x, e in zip(range(0, x1 + 1, 2), errs[::2]):
        out.append(lab(ox + x * s + s / 2, oy + 14, str(e)))
    out.append(lab(ox, 12, "(0,0) → (8,3)", anchor="start"))
    return pic(*out, h=oy + 18)


def bres_circle():
    r = 6; x, y, d = r, 0, 1 - r; pts = []
    while x >= y:
        pts.append((x, y)); y += 1
        if d < 0:
            d += 2 * y + 1
        else:
            x -= 1; d += 2 * (y - x) + 1
    s = 7.5; cx, cy = 110, 56; out = []
    allp = set()
    for a, b in pts:
        for p in ((a, b), (b, a), (-a, b), (-b, a), (a, -b), (b, -a), (-a, -b), (-b, -a)):
            allp.add(p)
    for a, b in allp:
        own = (a, b) in pts
        out.append(R(cx + a * s - s / 2, cy - b * s - s / 2, s, s, fill=LR if own else LB, stroke=Rd if own else B, sw=0.8))
    out.append(L(cx, cy, cx + r * s * math.cos(math.pi / 4), cy - r * s * math.sin(math.pi / 4), color=Gy, w=1, dash=True))
    out.append(lab(cx + r * s + 10, cy + 4, "(r, 0)", Rd, anchor="start"))
    return pic(*out, h=112)


# ---------------------------------------------------------------- fast inverse sqrt
def fisr_log():
    import struct
    xs = [0.25 + i * 0.05 for i in range(156)]
    bits = [(struct.unpack("<I", struct.pack("<f", x))[0] / 2 ** 23 - 127) for x in xs]
    curves = [[(x, b) for x, b in zip(xs, bits)], [(x, math.log2(x)) for x in xs]]
    return plot(curves, 0.25, 8, h=100, colors=(B, Rd), labels=[(6.2, 1.6, "log₂ x", Rd), (2.4, 2.7, "bits/2²³−127", B)])


# ---------------------------------------------------------------- pi spigot
def spigot_digits():
    w = 24; x0 = 44
    out = [lab(x0 - 6, 21, "digit", anchor="end"), boxes(x0, 6, ["2", "2", "2", "2", "2", "2", "…"], w=w, hi={i: B for i in range(6)}),
           lab(x0 - 6, 50, "worth", anchor="end")]
    fr = ["1", "1/3", "2/5", "3/7", "4/9", "5/11"]
    for i, f in enumerate(fr):
        out.append(lab(x0 + i * w + w / 2, 50, f, Rd if i else Gy))
    return pic(*out, h=60)


def spigot_carry():
    # one step of the conversion on 4 digits [2, 2, 2, 2], denominators 1, 3, 5, 7
    a = [2, 2, 2, 2]; n = len(a); carry = 0; new = [0] * n; carries = [0] * n
    for i in range(n - 1, 0, -1):
        v = 10 * a[i] + carry
        new[i] = v % (2 * i + 1); carry = (v // (2 * i + 1)) * i; carries[i] = carry
    v = 10 * a[0] + carry
    w = 34; x0 = 44
    out = [lab(x0 - 6, 21, "×10", anchor="end"), boxes(x0, 6, [str(10 * v) for v in a], w=w),
           lab(x0 - 6, 21 + 54, "keep", anchor="end"), boxes(x0 + w, 60, [str(v) for v in new[1:]], w=w, hi={0: B, 1: B, 2: B})]
    for i in range(n - 1, 0, -1):
        out.append(arrow(x0 + (i + 0.3) * w, 32, x0 + (i - 0.3) * w, 32 + 14, Rd))
        out.append(lab(x0 + i * w - 2, 54, f"+{carries[i]}", Rd, anchor="end", size=12))
    out.append(lab(x0 + w / 2, 92, f"{v} → 3", B))
    return pic(*out, h=98)


# ---------------------------------------------------------------- rope
def rope_tree():
    nodes = {"r": (110, 16, "9"), "a": (60, 54, "5"), "b": (160, 54, ""), }
    out = [edge(110, 16, 60, 52, r=12, color="#999999"), edge(110, 16, 160, 52, r=12, color="#999999")]
    out.append(node(110, 16, "9", stroke=B)); out.append(node(60, 54, "5"))
    out.append(edge(60, 54, 32, 84, r=12, color="#999999")); out.append(edge(60, 54, 88, 84, r=12, color="#999999"))
    for x, y, t, hi in ((32, 96, "Hello", False), (88, 96, "_my_", False), (160, 64, "name_is", True)):
        wd = len(t) * 8 + 8
        out.append(R(x - wd / 2, y - 12 if y > 70 else y, wd, 22, fill=LR if hi else "white", stroke=Rd if hi else "#999999", sw=1.2, rx=3))
        out.append(T(x, (y - 12 if y > 70 else y) + 15, t, size=12, mono=True, color=Rd if hi else None))
    out.append(lab(110 + 14, 12, "", B))
    out.append(lab(214, 20, "index 10", Rd, anchor="end"))
    return pic(*out, h=114)


def rope_lean():
    out = []
    pts = [(30 + k * 30, 14 + k * 20) for k in range(5)]
    for k, (x, y) in enumerate(pts):
        if k:
            out.append(edge(*pts[k - 1], x, y, r=9, color="#999999"))
        out.append(node(x, y, "", r=9))
        out.append(edge(x, y, x - 22, y + 20, r=9, r2=6, color="#999999")); out.append(C(x - 22, y + 20, 6, fill=LB, stroke=B, sw=1))
    out.append(lab(214, 30, "depth n", Rd, anchor="end"))
    return pic(*out, h=110)


# ---------------------------------------------------------------- skew heap
def skew_meld():
    out = []
    # right spines 1 -> 5 -> 9 and 2 -> 7 merge to 1 -> 2 -> 5 -> 7 -> 9
    A = [(30, 18, "1"), (54, 50, "5"), (78, 82, "9")]
    Bh = [(130, 18, "2"), (154, 50, "7")]
    for sp, col in ((A, B), (Bh, G)):
        for k, (x, y, t) in enumerate(sp):
            if k:
                out.append(edge(*sp[k - 1][:2], x, y, r=11, color=col))
            out.append(node(x, y, t, stroke=col, r=11))
    out.append(arrow(176, 50, 194, 50, Gy))
    out.append(lab(200, 40, "1 2 5", Rd, anchor="end")); out.append(lab(200, 64, "7 9", Rd, anchor="end"))
    out.append(lab(110, 108, "swap children", Rd))
    return pic(*out, h=114)


def skew_swap():
    out = []
    for ox, swapped in ((14, False), (118, True)):
        pts = [(ox + 40, 16), (ox + 62, 46), (ox + 80, 76)] if not swapped else [(ox + 48, 16), (ox + 26, 46), (ox + 8, 76)]
        for k, (x, y) in enumerate(pts):
            if k:
                out.append(edge(*pts[k - 1], x, y, r=10, color=Rd if not swapped else B))
            out.append(node(x, y, "", r=10, stroke=Rd if not swapped else B))
    out.append(arrow(100, 46, 116, 46, Gy))
    out.append(lab(68, 104, "right spine", Rd)); out.append(lab(160, 104, "now left", B))
    return pic(*out, h=110)


# ---------------------------------------------------------------- splay
def splay_zigzig():
    out = []
    L1 = {"z": (60, 16), "y": (40, 50), "x": (20, 84)}
    R1 = {"x": (170, 16), "y": (190, 50), "z": (210, 84)}
    for nodes, col in ((L1, None), (R1, None)):
        for a, b in (("z", "y"), ("y", "x")) if nodes is L1 else (("x", "y"), ("y", "z")):
            out.append(edge(*nodes[a], *nodes[b], r=11, color="#999999"))
        for k, (x, y) in nodes.items():
            out.append(node(x, y, k, stroke=Rd if k == "x" else "black", r=11))
    out.append(arrow(84, 50, 146, 50, Gy)); out.append(lab(115, 42, "zig-zig"))
    out.append(lab(115, 66, "depth 2 → 0", Rd))
    return pic(*out, h=100)


def splay_halve():
    out = []
    path = [(18 + k * 14, 14 + k * 12) for k in range(8)]
    for k, (x, y) in enumerate(path):
        if k:
            out.append(L(*path[k - 1], x, y, color="#999999", w=1.2))
        out.append(C(x, y, 4, fill=Rd if k == 7 else "white", stroke=Rd if k == 7 else "black", sw=1.2))
    out.append(lab(60, 120, "depth 7", Gy))
    tree = [((166, 14), (146, 38)), ((166, 14), (186, 38)), ((146, 38), (134, 62)), ((146, 38), (158, 62)), ((186, 38), (176, 62)), ((186, 38), (198, 62)), ((134, 62), (126, 86))]
    for a, b in tree:
        out.append(L(*a, *b, color="#999999", w=1.2))
    for p in {q for e in tree for q in e}:
        out.append(C(*p, 4, fill=Rd if p == (166, 14) else "white", stroke=Rd if p == (166, 14) else "black", sw=1.2))
    out.append(lab(166, 120, "depth 3", B))
    return pic(*out, h=126)


# ---------------------------------------------------------------- link-cut
def lc_evert():
    pts = {"r": (30, 20), "a": (70, 50), "u": (110, 80), "b": (150, 50), "v": (190, 20)}
    out = [edge(*pts["r"], *pts["a"], r=11, color=Gy), edge(*pts["a"], *pts["u"], r=11, color=Rd),
           edge(*pts["a"], *pts["b"], r=11, color=Rd), edge(*pts["b"], *pts["v"], r=11, color=Rd)]
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, stroke=Rd if k in "uv" else B if k == "r" else "black", r=11))
    out.append(lab(30, 48, "old root", B)); out.append(lab(110, 108, "evert(u)", Rd))
    return pic(*out, h=112)


# ---------------------------------------------------------------- Bloomier
def bloomier_outside():
    w = 30; x0 = rowx(6, w)
    vals = ["5", "3", "6", "0", "2", "7"]
    out = [boxes(x0, 24, vals, w=w, hi={0: Rd, 2: Rd, 5: Rd}, sub=[str(i) for i in range(6)])]
    for i in (0, 2, 5):
        out.append(arrow(110, 6, x0 + i * w + w / 2, 22, Rd))
    out.append(lab(110, 82, "5 ⊕ 6 ⊕ 7 = 4", Rd)); out.append(lab(110, 98, "check bits: no", B))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Tarjan SCC
def tarjan_low():
    pos = {"a": (24, 26), "b": (80, 26), "c": (52, 80), "d": (140, 26), "e": (196, 26), "f": (168, 80)}
    il = {"a": "0/0", "b": "1/0", "c": "2/0", "d": "3/3", "e": "4/3", "f": "5/3"}
    out = []
    for a, b in (("a", "b"), ("b", "c"), ("c", "a"), ("b", "d"), ("d", "e"), ("e", "f"), ("f", "d")):
        col = B if a in "abc" and b in "abc" else Rd if a in "def" and b in "def" else Gy
        out.append(edge(*pos[a], *pos[b], r=12, color=col, arrow=True))
    for k, (x, y) in pos.items():
        col = B if k in "abc" else Rd
        out.append(node(x, y, k, stroke=col, r=12))
        out.append(lab(x, y + 26 if y > 50 else y - 16, il[k], col))
    out.append(lab(110, 110, "index / low", Gy))
    return pic(*out, h=114)


# ---------------------------------------------------------------- Hopcroft-Karp
def hk_paths():
    L_ = [(40, 16 + k * 28) for k in range(4)]; R_ = [(180, 16 + k * 28) for k in range(4)]
    matched = [(1, 0), (2, 2)]
    edges_ = [(0, 0), (1, 0), (1, 1), (2, 2), (2, 1), (3, 2), (3, 3)]
    aug = {(0, 0), (1, 0), (1, 1)}
    out = []
    for i, j in edges_:
        if (i, j) in matched:
            col, wd = B, 2.4
        elif (i, j) in aug:
            col, wd = Rd, 1.8
        else:
            col, wd = "#999999", 1
        out.append(edge(*L_[i], *R_[j], r=10, color=col, w=wd, dash=(i, j) in aug and (i, j) not in matched))
    for k in range(4):
        out.append(node(*L_[k], f"{k}", r=10, size=12)); out.append(node(*R_[k], "abcd"[k], r=10, size=12))
    return pic(*out, h=112)


def hk_konig():
    L_ = [(40, 16 + k * 30) for k in range(3)]; R_ = [(180, 16 + k * 30) for k in range(3)]
    edges_ = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
    matched = [(0, 0), (2, 1)]
    out = []
    for i, j in edges_:
        out.append(edge(*L_[i], *R_[j], r=10, color=B if (i, j) in matched else "#999999", w=2.4 if (i, j) in matched else 1))
    cover = {("R", 0), ("L", 2)}
    for k in range(3):
        out.append(node(*L_[k], str(k), r=10, size=12, stroke=Rd if ("L", k) in cover else "black"))
        out.append(node(*R_[k], "abc"[k], r=10, size=12, stroke=Rd if ("R", k) in cover else "black"))
    out.append(lab(110, 110, "cover {a, 2}: 2", Rd))
    return pic(*out, h=116)


# ---------------------------------------------------------------- blossom
def blossom_base():
    pos = {"r": (20, 56), "b": (70, 56), "x": (120, 20), "y": (170, 38), "z": (170, 74), "w": (120, 92)}
    out = [edge(*pos["r"], *pos["b"], r=11, color=B, w=2.4)]
    cyc = ["b", "x", "y", "z", "w", "b"]
    for a, c in zip(cyc, cyc[1:]):
        m = (a, c) in (("x", "y"), ("z", "w"))
        out.append(edge(*pos[a], *pos[c], r=11, color=B if m else Gy, w=2.4 if m else 1.2))
    for k, (x, y) in pos.items():
        out.append(node(x, y, "b" if k != "r" else "r", stroke=O if k != "r" else "black", r=11, size=12))
    out.append(lab(170, 110, "base[v] = b", O))
    return pic(*out, h=114)


CUES = {
"kahan-summation": [
    ("intuition", kahan_crumbs(), "Adding a tiny $x$ to a big sum: the last digit does not fit and is rounded off; Kahan keeps it in $c$ and adds it back next time."),
    ("neumaier", kahan_neumaier(), "On $1, 10^{100}, 1, -10^{100}$ plain summation and Kahan both return $0$; Neumaier's check of the larger operand returns $2$.", "Kahan's version assumes"),
],
"bresenham": [
    ("intuition", bres_line(), "From $(0, 0)$ to $(8, 3)$: one pixel per column, and the error (every other value shown) decides when to step up."),
    ("all-directions", bres_circle(), "A circle of radius $6$: the red eighth is computed from $(r, 0)$, the other seven are its mirror images.", "The same error-term idea draws circles"),
],
"fast-inverse-sqrt": [
    ("intuition", fisr_log(), "A float's bits read as an integer, scaled by $2^{-23}$ and shifted by $127$, follow $\\log_2 x$ to within $0.09$."),
],
"pi-spigot": [
    ("intuition", spigot_digits(), "$\\pi = 2 + \\frac13(2 + \\frac25(2 + \\frac37(2 + \\cdots)))$: every digit is $2$, and place $i$ is worth $\\frac{i}{2i+1}$ of the one before."),
    ("converting-to-decimal", spigot_carry(), "Four digits times ten: each place keeps $10a_i$ plus the carry modulo $2i + 1$, carries the rest left, and $3$ falls out.", "To get the first decimal digit"),
],
"rope": [
    ("intuition", rope_tree(), "$Hello\\_my\\_name\\_is$ in three leaves: index $10$ is past the root's $9$, so the search goes right and reads character $1$ of the last leaf."),
    ("balance", rope_lean(), "Appending one character at a time: every new leaf hangs off the right, and the depth grows with $n$.", "Appending one character at a time"),
],
"skew-heap": [
    ("intuition", skew_meld(), "Melding right spines $1, 5, 9$ and $2, 7$ interleaves them into $1, 2, 5, 7, 9$; then each node on it swaps its children."),
    ("why-it-works", skew_swap(), "The swap turns the long right spine just built into a left one, so the next meld does not walk it.", "Meld costs the length"),
],
"splay-tree": [
    ("intuition", splay_zigzig(), "Zig-zig: $x$, two levels down on the left, rises to the root in one double rotation."),
    ("why-it-works", splay_halve(), "Splaying the deepest node of an $8$-node path (red) brings it to the root, and the rest of the path ends up about half as deep.", "Sleator and Tarjan give each node"),
],
"link-cut-tree": [
    ("preferred-paths", "move:img/paths.svg", "The tree splits into preferred paths, each kept in a splay tree."),
    ("link-cut-evert", lc_evert(), "Evert $u$: with $u$ as the root, the path $u$ to $v$ (red) is a root path, which one access exposes.", "To answer about an arbitrary path"),
],
"bloomier-filter": [
    ("keys-outside", bloomier_outside(), "A key never inserted reads cells $0, 2, 5$ and gets $5 \\oplus 6 \\oplus 7 = 4$, garbage; its check bits do not match.", "A key that was never inserted"),
],
"tarjan-scc": [
    ("intuition", tarjan_low(), "DFS from $a$: $b, c$ climb back to index $0$ and $e, f$ to $3$; $a$ and $d$ have low $=$ index, so each starts a component."),
],
"hopcroft-karp": [
    ("intuition", hk_paths(), "Matched edges $1a$ and $2c$ (blue): the shortest augmenting path $0 \\to a \\to 1 \\to b$ (red) alternates unmatched and matched edges, and flipping it adds one."),
    ("konig", hk_konig(), "Two matched edges, and the two red vertices $a$ and $2$ touch every edge: Kőnig's theorem.", "A maximum matching also gives"),
],
"blossom": [
    ("shrinking-blossoms", "move:img/contracted.svg", "Shrink the blossom to one vertex, search, then expand the path."),
    ("implementation", blossom_base(), "Contracting the odd cycle sets $base[v] = b$ for all five of its vertices; the search then treats them as one.", "The demo's code does not build"),
],
}
