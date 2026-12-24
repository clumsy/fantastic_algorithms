"""Small drawings for the margin cues (tools/margin.py): each function returns an SVG string 220 units wide.
The detailed cues build on these through richlib.py; labels are at least 12 units and short (margin.py checks).

The colours are the figure palette's (style.css recolours them per theme): black, gray, #999999, #dddddd,
#eeeeee, white, red, blue, darkgreen, darkorange, purple, teal, brown, and the light fills #dde6ff (blue),
#ffe5e5 (red), #dff2dd (green). Every drawing gets class="fig" so those rules reach it.

Specs are short strings, so a post's cues stay readable in cues*.py:
  row("3 1 4 1 5", hi={1: "red"})            boxes in a line; hi colours cells, mark= puts a caret under one
  graph("a:1,1 b:4,1 c:2,3 | a-b b>c* c-a", w=...)   nodes at grid points, - undirected, > directed, * red edge,
                                              ! blue edge, ~ dashed; node colours as "a=red" after the edges
  tree("a(b(d,e),c*)")                        nested children; * red node, ! blue node, ~ dashed edge to it
  plot([f, g], 0, 1)                          curves of python functions, with optional dots
  points([(x, y), ...], poly=[...])           scatter in the unit square with optional polygon or circle
  grid(["..#", "#.."], {"#": "blue"})         a coloured grid of cells
  formula("a^2 + b^2", "= c^2")               one to three lines of large text
  bars([3, 1, 4], hi={0: "red"})              a bar chart
  flow(["input", "hash", "bits"])             boxes joined by arrows
  stack(a, b)                                 two drawings, one above the other
The maths in the labels ("x mod 5", "2³² cells") is typeset by mathlabel.py; Tex(...) and Plain(...) say what is maths
where it can't tell. Monospaced labels stay as they are.
"""
import html
import math
import re

from mathlabel import label, Plain, Tex  # noqa: F401  (Tex and Plain for the cues)

W = 220
LIGHT = {"blue": "#dde6ff", "red": "#ffe5e5", "darkgreen": "#dff2dd", "green": "#dff2dd", "darkorange": "#ffe2d9",
         "purple": "#f3e0ff", "gray": "#eeeeee", "teal": "#dde6ff", "brown": "#f1e1e1"}


def esc(s):
    return html.escape(str(s), quote=True)


def svg(body, h):
    if "data-box" in body:                   # beside a formula, a letter on its own (a node, an axis) is a variable too
        body = re.sub(r'<text x="([^"]*)" y="([^"]*)" font-size="([^"]*)" text-anchor="([^"]*)"(?: fill="([^"]*)")?>([A-Za-z])</text>',
                      lambda m: label(m[1], m[2], Tex(f"${m[6]}$"), float(m[3]) if "." in m[3] else int(m[3]), m[5] or "black", m[4], "sans", box=True), body)
    return (f'<svg class="fig" viewBox="0 0 {W} {h:.0f}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="system-ui, -apple-system, Helvetica, Arial, sans-serif">{body}</svg>')


def roots(s):
    """escape s, and draw a square root's bar over what it covers: √(d² − r²) and √n become √ followed by an
    overlined d² − r² or n (the brackets only marked the extent, the bar now shows it)"""
    out, i = [], 0
    s = str(s)
    while i < len(s):
        if s[i] == "√" and i + 1 < len(s):
            if s[i + 1] == "(":
                depth, j = 0, i + 1
                while j < len(s):
                    depth += s[j] == "("; depth -= s[j] == ")"
                    if depth == 0:
                        break
                    j += 1
                inner, i = s[i + 2:j], j + 1
            else:
                m = re.match(r"[\w²³ⁿπσ.]+", s[i + 1:])
                inner = m.group(0) if m else s[i + 1]
                i += 1 + len(inner)
            out.append(esc("√") + f'<tspan text-decoration="overline">{esc(inner)}</tspan>')
        else:
            out.append(esc(s[i])); i += 1
    return "".join(out)


def T(x, y, s, size=13, color=None, anchor="middle", italic=False, mono=False, weight=None):
    maths = None if mono or weight else label(f"{x:.1f}", f"{y:.1f}", s, size, color or "black", anchor, "sans", ' font-style="italic"' if italic else "", italic, box=True)
    if maths:
        return maths
    a = f' fill="{color}"' if color else ""
    a += ' font-style="italic"' if italic else ""
    a += ' font-family="Menlo, monospace"' if mono else ""
    a += f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}"{a}>{roots(s)}</text>'


def L(x1, y1, x2, y2, color="black", w=1.2, dash=False, arrow=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    mk = color if color in ("black", "red", "blue", "gray", "darkgreen", "darkorange", "purple") else "gray"
    m = f' marker-end="url(#cue-ar-{mk})"' if arrow else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}{m}/>'


def R(x, y, w, h, fill="white", stroke="black", sw=1, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}"/>'


def C(x, y, r, fill="white", stroke="black", sw=1.2, dash=False):
    d = ' stroke-dasharray="3 2"' if dash else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def P(points, color="black", w=1.5, fill="none", dash=False, close=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    tag = "polygon" if close else "polyline"
    return f'<{tag} points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}/>'


def markers(colors):
    return "<defs>" + "".join(
        f'<marker id="cue-ar-{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in colors) + "</defs>"


ARROWS = markers(["black", "red", "blue", "gray", "darkgreen", "darkorange", "purple"])


def _tw(s, size, mono):
    """rough text width in drawing units"""
    return len(str(s)) * size * (0.62 if mono else 0.5)


def row(items, hi=None, mark=None, label=None, sub=None, size=None, mono=True, fills=None, y0=8, gap=0):
    """boxes in a line: items is a list or a space-separated string; hi = {index: colour} (text and border),
    fills = {index: colour} (light fill), mark = index or list of indices (caret below), sub = labels below.
    Each box is as wide as its text needs, at least 18; the row shrinks to fit 210 units."""
    if isinstance(items, str):
        items = items.split()
    n = len(items)
    hi, fills = hi or {}, fills or {}
    fs = size or 13
    ws = [max(18, _tw(s, fs, mono) + 8) for s in items]
    total = sum(ws) + gap * (n - 1)
    if total > W - 10:                       # shrink boxes and text together
        k = (W - 10) / total
        ws = [w * k for w in ws]; fs = max(12, fs * k); total = W - 10
    if all(w == ws[0] for w in ws) and ws[0] < 26 and total < W - 10:   # equal short cells: make them square-ish
        ws = [min(26, (W - 10) / n - gap)] * n
        total = sum(ws) + gap * (n - 1)
    xs = [(W - total) / 2]
    for w in ws[:-1]:
        xs.append(xs[-1] + w + gap)
    out = []
    if label:
        out.append(T(W / 2, y0 + 10, label, size=12, color="gray"))
        y0 += 16
    for i, s in enumerate(items):
        x, cw = xs[i], ws[i]
        col = hi.get(i)
        fill = LIGHT.get(fills.get(i), fills.get(i, "white")) if i in fills else (LIGHT.get(col, "white") if col else "white")
        out.append(R(x, y0, cw, 24, fill=fill, stroke=col or "black", sw=1.6 if col else 1))
        out.append(T(x + cw / 2, y0 + 12 + fs * 0.36, s, size=fs, color=col, mono=mono))
    h = y0 + 30
    if sub:
        sub = sub.split() if isinstance(sub, str) else sub
        for i, t in enumerate(sub):
            if t != "_" and i < n:
                out.append(T(xs[i] + ws[i] / 2, y0 + 38, t, size=12, color="gray"))
        h += 14
    if mark is not None:
        for m in ([mark] if isinstance(mark, int) else mark):
            x = xs[m] + ws[m] / 2
            out.append(P([(x - 4, h + 6), (x, h), (x + 4, h + 6)], color="red", fill="red", close=True))
        h += 8
    return svg(ARROWS + "".join(out), h + 4)


def rows(*specs, labels=None, **kw):
    """several rows stacked: each spec is (items, hi) or items"""
    parts = []
    for k, s in enumerate(specs):
        items, hi = (s if isinstance(s, tuple) else (s, None))
        parts.append(row(items, hi=hi, label=(labels[k] if labels and k < len(labels) else None), **kw))
    return stack(*parts)


def _parse_graph(spec):
    nodes_s, edges_s = (spec.split("|") + [""])[:2]
    pos = {}
    for tok in nodes_s.split():
        name, xy = tok.split(":")
        x, y = xy.split(",")
        pos[name] = (float(x), float(y))
    edges, ncol = [], {}
    for tok in edges_s.split():
        if "=" in tok:
            n, c = tok.split("=")
            ncol[n] = c
            continue
        col = "red" if "*" in tok else "blue" if "!" in tok else "gray" if "~" in tok else "black"
        dash = "~" in tok
        t = tok.replace("*", "").replace("!", "").replace("~", "")
        lab = None
        if "/" in t:
            t, lab = t.split("/")
        d = ">" in t
        a, b = t.split(">" if d else "-")
        edges.append((a, b, d, col, dash, lab))
    return pos, edges, ncol


def graph(spec, labels=True, r=9, h=None, wscale=None):
    """nodes "name:x,y" on a grid (x 0..10, y 0..6 by default), then "|" and edges"""
    pos, edges, ncol = _parse_graph(spec)
    xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
    gx0, gx1, gy0, gy1 = min(xs), max(xs), min(ys), max(ys)
    sx = (W - 2 * r - 16) / max(1e-9, gx1 - gx0) if gx1 > gx0 else 1
    hh = h or (min(120, (gy1 - gy0) * sx + 2 * r + 16) if gy1 > gy0 else 2 * r + 16)
    sy = (hh - 2 * r - 16) / max(1e-9, gy1 - gy0) if gy1 > gy0 else 1
    s = (min(sx, sy) if gy1 > gy0 and gx1 > gx0 else sx if gx1 > gx0 else sy) if wscale is None else wscale
    ox = (W - (gx1 - gx0) * s) / 2 - gx0 * s
    oy = (hh - (gy1 - gy0) * s) / 2 - gy0 * s
    X = lambda n: (ox + pos[n][0] * s, oy + pos[n][1] * s)
    out = []
    for a, b, d, col, dash, lab in edges:
        (x1, y1), (x2, y2) = X(a), X(b)
        if a == b:
            out.append(f'<circle cx="{x1:.1f}" cy="{y1 - r - 6:.1f}" r="7" fill="none" stroke="{col}" stroke-width="1.2"/>')
            continue
        L_ = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L_, (y2 - y1) / L_
        out.append(L(x1 + ux * r, y1 + uy * r, x2 - ux * (r + (2 if d else 0)), y2 - uy * (r + (2 if d else 0)), color=col, w=2 if col in ("red", "blue") else 1.2, dash=dash, arrow=d))
        if lab:
            out.append(T((x1 + x2) / 2 - uy * 8, (y1 + y2) / 2 + ux * 8 + 4, lab, size=12, color=col if col != "black" else "gray"))
    for n in pos:
        x, y = X(n)
        c = ncol.get(n)
        out.append(C(x, y, r, fill=LIGHT.get(c, "white") if c else "white", stroke=c or "black", sw=2 if c else 1.2))
        if labels:
            out.append(T(x, y + 4, n.replace("_", " "), size=13 if len(n) < 3 else 12, italic=True, color=c))
    return svg(ARROWS + "".join(out), hh)


def _parse_tree(s):
    """ "a(b,c(d))" -> (label, mark, [children]); marks: * red, ! blue, ~ dashed edge, ? hollow"""
    i = 0
    def node():
        nonlocal i
        j = i
        while i < len(s) and s[i] not in "(),":
            i += 1
        tok = s[j:i].strip()
        mark = "".join(ch for ch in tok if ch in "*!~?")
        lab = tok.strip("*!~?")
        kids = []
        if i < len(s) and s[i] == "(":
            i += 1
            kids.append(node())
            while s[i] == ",":
                i += 1
                kids.append(node())
            i += 1
        return (lab, mark, kids)
    return node()


def tree(spec, r=9, dy=30, h=None, note=None, labels=True):
    t = _parse_tree(spec.replace(" ", ""))
    leaves = []
    def count(n):
        return 1 if not n[2] else sum(count(k) for k in n[2])
    def depth(n):
        return 1 + max([depth(k) for k in n[2]], default=0)
    nl, dp = count(t), depth(t)
    step = min(34, (W - 20) / max(1, nl))
    pos = []
    def place(n, x0, d):
        w = count(n) * step
        if n[2]:
            xs = []; x = x0
            for k in n[2]:
                xs.append(place(k, x, d + 1)); x += count(k) * step
            cx = (xs[0][0] + xs[-1][0]) / 2
        else:
            cx = x0 + step / 2
        me = (cx, 14 + d * dy, n)
        pos.append(me)
        if n[2]:
            for k in xs: me_children.append((me, k))
        return me
    me_children = []
    place(t, (W - nl * step) / 2, 0)
    out = []
    for (px, py, _), (cx, cy, cn) in me_children:
        col = "red" if "*" in cn[1] else "blue" if "!" in cn[1] else "gray"
        out.append(L(px, py + r, cx, cy - r, color=col if col != "gray" else "#999999", w=1.2, dash="~" in cn[1]))
    for x, y, n in pos:
        col = "red" if "*" in n[1] else "blue" if "!" in n[1] else None
        if n[0] == "":
            out.append(C(x, y, 3, fill="#999999", stroke="#999999")); continue
        fill = LIGHT.get(col, "white") if col else "white"
        if not labels:
            out.append(C(x, y, r * 0.7, fill=col or "white", stroke=col or "black", sw=1.4, dash="?" in n[1])); continue
        if len(n[0]) <= 2:
            out.append(C(x, y, r, fill=fill, stroke=col or "black", sw=2 if col else 1.2, dash="?" in n[1]))
        else:                               # a longer label gets a rounded box
            bw = min(step - 2, max(2 * r, _tw(n[0], 10, False) + 8))
            fs = 12
            out.append(R(x - bw / 2, y - r, bw, 2 * r, fill=fill, stroke=col or "black", sw=2 if col else 1.2, rx=r))
            out.append(T(x, y + fs * 0.36, n[0], size=fs, color=col)); continue
        out.append(T(x, y + 4.5, n[0], size=12.5, color=col))
    hh = h or (14 + (dp - 1) * dy + r + 8)
    if note:
        out.append(T(W / 2, hh + 6, note, size=12, color="gray")); hh += 16
    return svg("".join(out), hh)


def plot(fs, x0, x1, y0=None, y1=None, colors=("black", "red", "blue", "darkgreen"), h=120, dots=None,
         dashed=(), axis=True, vlines=(), hlines=(), labels=None, n=120, fill=None):
    """fs: functions of x, or lists of (x, y); dots: [(x, y, colour)]"""
    curves = []
    for f in fs:
        curves.append(f if isinstance(f, list) else [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)])
    ys = [y for c in curves for _, y in c if y is not None and math.isfinite(y)] + [y for _, y, _ in (dots or [])]
    lo = min(ys) if y0 is None else y0
    hi_ = max(ys) if y1 is None else y1
    if hi_ - lo < 1e-12: hi_ = lo + 1
    X = lambda x: 12 + (x - x0) / (x1 - x0) * (W - 24)
    Y = lambda y: h - 10 - (min(max(y, lo), hi_) - lo) / (hi_ - lo) * (h - 20)
    out = []
    if axis:
        out.append(L(12, Y(max(lo, min(0, hi_))) if lo <= 0 <= hi_ else h - 10, W - 12, Y(max(lo, min(0, hi_))) if lo <= 0 <= hi_ else h - 10, color="#999999", w=1))
    for v in vlines: out.append(L(X(v), 8, X(v), h - 10, color="#999999", w=1, dash=True))
    for v in hlines: out.append(L(12, Y(v), W - 12, Y(v), color="#999999", w=1, dash=True))
    if fill:
        c = curves[0]
        out.append(P([(X(c[0][0]), Y(max(lo, 0)))] + [(X(x), Y(y)) for x, y in c] + [(X(c[-1][0]), Y(max(lo, 0)))], color="none", fill=LIGHT.get(fill, fill), w=0, close=True))
    for k, c in enumerate(curves):
        seg = []; segs = []
        for x, y in c:
            if y is None or not math.isfinite(y) or y < lo - (hi_ - lo) or y > hi_ + (hi_ - lo):
                if seg: segs.append(seg); seg = []
            else:
                seg.append((X(x), Y(y)))
        if seg: segs.append(seg)
        for sg in segs:
            out.append(P(sg, color=colors[k % len(colors)], w=1.8, dash=k in dashed))
    for x, y, col in (dots or []):
        out.append(C(X(x), Y(y), 3.2, fill=col, stroke=col))
    for x, y, s, col in (labels or []):
        out.append(T(X(x), Y(y), s, size=12, color=col))
    return svg("".join(out), h)


def points(pts, poly=None, circle=None, colors=None, h=140, hull_color="red", segs=None, r=2.6, box=(0, 1, 0, 1), closed=True, labels=None):
    """points in box (x0, x1, y0, y1); poly: list of points or indices drawn as a polygon"""
    x0, x1, y0, y1 = box
    s = min((W - 20) / (x1 - x0), (h - 16) / (y1 - y0))
    ox = (W - (x1 - x0) * s) / 2; oy = (h - (y1 - y0) * s) / 2
    X = lambda p: (ox + (p[0] - x0) * s, oy + (y1 - p[1]) * s)
    out = []
    if poly:
        pp = [pts[i] if isinstance(i, int) else i for i in poly]
        out.append(P([X(p) for p in pp], color=hull_color, w=1.8, close=closed))
    if circle:
        (cx, cy), rr = circle
        x, y = X((cx, cy))
        out.append(C(x, y, rr * s, fill="none", stroke="blue", sw=1.5))
    for a, b, col in (segs or []):
        out.append(L(*X(a), *X(b), color=col, w=1.6))
    for i, p in enumerate(pts):
        col = (colors or {}).get(i, "black") if isinstance(colors, dict) else "black"
        x, y = X(p)
        out.append(C(x, y, r, fill=col, stroke=col, sw=1))
    for p, txt, col in (labels or []):
        x, y = X(p)
        out.append(T(x + 6, y - 4, txt, size=12, color=col, anchor="start"))
    return svg("".join(out), h)


def grid(cells, cmap=None, text=None, h=None, label=None, cell=None):
    """cells: list of strings, one character per cell; cmap: char -> colour (light fills for named colours)"""
    cmap = cmap or {}
    nr, nc = len(cells), max(len(r) for r in cells)
    cs = cell or min(22, (W - 20) / nc, ((h or 140) - 10 - (14 if label else 0)) / nr)
    ox = (W - nc * cs) / 2; oy = 6 + (14 if label else 0)
    out = []
    if label: out.append(T(W / 2, 14, label, size=12, color="gray"))
    for i, r in enumerate(cells):
        for j, ch in enumerate(r):
            col = cmap.get(ch)
            fill = col if col and col.startswith("#") else LIGHT.get(col, col) if col else "white"
            out.append(R(ox + j * cs, oy + i * cs, cs, cs, fill=fill, stroke="#999999", sw=0.6))
            t = (text or {}).get((i, j))
            if t is None and ch not in cmap and ch not in ". ":
                t = ch
            if t:
                out.append(T(ox + j * cs + cs / 2, oy + i * cs + cs / 2 + 4, t, size=min(12, cs * 0.6), mono=True))
    return svg("".join(out), h or (oy + nr * cs + 6))


def formula(*lines, size=17, colors=None, mono=False):
    out = []
    y = 26
    for k, ln in enumerate(lines):
        col = (colors or [None] * len(lines))[k] if colors else None
        out.append(T(W / 2, y, ln, size=size if k == 0 else size - 2, color=col, mono=mono, italic=not mono and k == 0))
        y += size + 9
    return svg("".join(out), y - 6).replace("<svg ", '<svg data-kind="formula" ', 1)


def bars(values, hi=None, labels=None, h=100, color="#999999", line=None):
    hi = hi or {}
    n = len(values); m = max(values) or 1
    bw = (W - 20) / n
    out = []
    for i, v in enumerate(values):
        col = hi.get(i)
        bh = (h - 22) * v / m
        out.append(R(10 + i * bw + 2, h - 14 - bh, bw - 4, bh, fill=LIGHT.get(col, col) if col else "#eeeeee", stroke=col or "#999999", sw=1.4 if col else 1))
        if labels:
            out.append(T(10 + i * bw + bw / 2, h - 3, labels[i], size=12, color="gray"))
    if line is not None:
        y = h - 14 - (h - 22) * line / m
        out.append(L(8, y, W - 8, y, color="red", w=1.2, dash=True))
    out.append(L(8, h - 14, W - 8, h - 14, color="black", w=1))
    return svg("".join(out), h)


def flow(steps, colors=None, vertical=False, sizes=None):
    n = len(steps)
    out = []
    if vertical:
        bh, gap = 22, 12
        for i, s in enumerate(steps):
            y = 6 + i * (bh + gap); col = (colors or {}).get(i)
            out.append(R(30, y, W - 60, bh, fill=LIGHT.get(col, "white") if col else "white", stroke=col or "black", rx=4))
            out.append(T(W / 2, y + 15, s, size=12, color=col))
            if i + 1 < n:
                out.append(L(W / 2, y + bh, W / 2, y + bh + gap - 1, color="gray", arrow=True))
        return svg(ARROWS + "".join(out), 6 + n * (bh + gap) - gap + 6)
    gap = 14
    bw = (W - 8 - gap * (n - 1)) / n
    for i, s in enumerate(steps):
        x = 4 + i * (bw + gap); col = (colors or {}).get(i)
        out.append(R(x, 8, bw, 30, fill=LIGHT.get(col, "white") if col else "white", stroke=col or "black", rx=4))
        out.append(T(x + bw / 2, 27, s, size=(sizes or {}).get(i, max(7.5, min(12, bw / max(1, len(s)) * 1.75))), color=col))
        if i + 1 < n:
            out.append(L(x + bw + 1, 23, x + bw + gap - 1, 23, color="gray", arrow=True))
    return svg(ARROWS + "".join(out), 46)


def stack(*parts, gap=4):
    """put drawings one above another"""
    out, y = [], 0
    for p in parts:
        h = float(p.split('viewBox="0 0 ')[1].split('"')[0].split()[1])
        inner = p[p.index(">") + 1: p.rindex("</svg>")]
        out.append(f'<g transform="translate(0,{y:.1f})">{inner}</g>')
        y += h + gap
    return svg("".join(out), y - gap)


def text(s, size=12, color="gray"):
    """a line of plain text as a drawing, for labels between stacked parts"""
    return svg(T(W / 2, size + 2, s, size=size, color=color), size + 6)


def cells(colors, mark=None, size=None, gap=3, rows_=None, h=None):
    """squares without text: colors is a list of colour names (None for empty), or a list of such lists for
    several rows; mark puts a red caret under one or more cells of the last row"""
    rws = colors if colors and isinstance(colors[0], (list, tuple)) else [colors]
    n = max(len(r) for r in rws)
    cs = size or min(22, (W - 10 - gap * (n - 1)) / n)
    x0 = (W - n * cs - gap * (n - 1)) / 2
    out = []
    y = 6
    for r in rws:
        for i, c in enumerate(r):
            if c == "_":
                continue
            out.append(R(x0 + i * (cs + gap), y, cs, cs, fill=(c if c in ("black", "gray") else LIGHT.get(c, c)) if c else "white",
                         stroke=c if c and c not in ("gray",) else "#999999", sw=1.4 if c else 1, rx=2))
        y += cs + gap + 2
    if mark is not None:
        for m in ([mark] if isinstance(mark, int) else mark):
            x = x0 + m * (cs + gap) + cs / 2
            out.append(P([(x - 4, y + 6), (x, y), (x + 4, y + 6)], color="red", fill="red", close=True))
        y += 8
    return svg("".join(out), h or y + 4)
