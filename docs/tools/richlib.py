"""Helpers for the detailed margin cues (cues_rich.py and cues_r*.py): drawings 220 units wide that carry a post's own
example, with short labels (a value, a name, an index) of at least 12 units, highlights and arrows.

  node(x, y, "5", stroke=B, fill=LB, sub="a")      a circle with a value inside and an optional name above
  edge(x1, y1, x2, y2, label="3", arrow=True)       a line between two nodes, trimmed to their circles
  net(nodes, edges, h)                              a whole graph: nodes {name: (x, y, text[, colour[, sub]])},
                                                    edges [(a, b[, label[, colour[, "d" arrow / "-" dashed]]])]
  boxes(x0, y, items, hi={i: colour}, fills=..., sub=[...])   a row of cells; row(...) centres one
  arc(x1, x2, y, ...)                               a curved link above (or below) a row
  brace(x1, x2, y, "label")                         a bracket under a span, with a label
  lab(x, y, "text", colour)                         a 12-unit label
  arrow(x1, y1, x2, y2, colour)                     an arrow
  vbars(values, hi=..., labels=..., h=...)          bars with their values on top
  btree(values, ...)                                a complete binary tree of values, heap order
Colours are the figure palette's, so style.css recolours them per theme.
"""
import math
from cuelib import svg, T, L, R, C, P, ARROWS, W, LIGHT, plot, points, stack

B, Rd, G, O, Pu, Gy = "blue", "red", "darkgreen", "darkorange", "purple", "gray"
LB, LR, LG, LO = "#dde6ff", "#ffe5e5", "#dff2dd", "#ffe2d9"
FILL = {B: LB, Rd: LR, G: LG, O: LO, Pu: "#f3e0ff", Gy: "#eeeeee"}


def pic(*parts, h=100):
    """an SVG of the given fragments, with the arrowheads defined"""
    return svg(ARROWS + "".join(parts), h)


def lab(x, y, s, color=Gy, anchor="middle", size=12, italic=False, mono=False):
    return T(x, y, s, size=size, color=color, anchor=anchor, italic=italic, mono=mono)


def arrow(x1, y1, x2, y2, color=Gy, w=1.4, dash=False):
    return L(x1, y1, x2, y2, color=color, w=w, dash=dash, arrow=True)


def node(x, y, text, stroke="black", fill=None, r=12, size=13, sub=None, subcol=Gy, dash=False):
    fill = fill if fill is not None else FILL.get(stroke, "white") if stroke != "black" else "white"
    out = C(x, y, r, fill=fill, stroke=stroke, sw=1.8 if stroke != "black" else 1.2, dash=dash)
    if text != "":
        out += T(x, y + size * 0.36, text, size=size, color=stroke if stroke != "black" else None)
    if sub is not None:
        out += T(x, y - r - 4, sub, size=12, color=subcol)
    return out


def edge(x1, y1, x2, y2, r=12, color="black", w=1.2, label=None, dash=False, arrow=False, lcol=None, off=9, r2=None):
    r2 = r if r2 is None else r2
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    w = 2 if color in (Rd, B, G, O, Pu) and w == 1.2 else w
    out = L(x1 + ux * r, y1 + uy * r, x2 - ux * (r2 + (2 if arrow else 0)), y2 - uy * (r2 + (2 if arrow else 0)), color=color, w=w, dash=dash, arrow=arrow)
    if label is not None:
        out += T((x1 + x2) / 2 - uy * off, (y1 + y2) / 2 + ux * off + 4, label, size=12, color=lcol or (color if color not in ("black", "#999999") else Gy))
    return out


def net(nodes, edges, h, r=12, extra=""):
    """nodes {name: (x, y, text[, colour[, sub]])}; edges [(a, b[, label[, colour[, flags]]])], flags: d arrow, - dashed,
    ' a label on the other side"""
    out = []
    for e in edges:
        a, b = e[0], e[1]
        label = e[2] if len(e) > 2 else None
        col = e[3] if len(e) > 3 and e[3] else "black"
        fl = e[4] if len(e) > 4 else ""
        (x1, y1), (x2, y2) = nodes[a][:2], nodes[b][:2]
        out.append(edge(x1, y1, x2, y2, r=r, color=col, label=label, arrow="d" in fl, dash="-" in fl, off=-9 if "'" in fl else 9))
    for k, v in nodes.items():
        x, y, t = v[:3]
        col = v[3] if len(v) > 3 and v[3] else "black"
        sub = v[4] if len(v) > 4 else None
        out.append(node(x, y, t, stroke=col, r=r, sub=sub))
    return svg(ARROWS + "".join(out) + extra, h)


def boxes(x0, y, items, w=22, h=22, hi=None, fills=None, size=13, sub=None, subcol=Gy, mono=True, stroke="#999999"):
    """a row of labelled cells starting at x0; hi: index -> colour (border and text), fills: index -> fill colour
    (a palette name gets its light fill); sub: labels below, None to skip one"""
    hi, fills, out = hi or {}, fills or {}, []
    for i, s in enumerate(items):
        if s is None:
            continue
        col = hi.get(i)
        f = fills.get(i, FILL.get(col, "white") if col else "white")
        f = FILL.get(f, f)
        out.append(R(x0 + i * w, y, w, h, fill=f, stroke=col or stroke, sw=1.8 if col else 0.8))
        if s != "":
            out.append(T(x0 + i * w + w / 2, y + h / 2 + size * 0.36, s, size=size, color=col, mono=mono))
        if sub and i < len(sub) and sub[i] is not None:
            out.append(T(x0 + i * w + w / 2, y + h + 13, sub[i], size=12, color=subcol))
    return "".join(out)


def rowx(n, w):
    """the x0 that centres n cells of width w"""
    return (W - n * w) / 2


def cw(n, most=26, least=14):
    """a cell width that fits n cells in the drawing"""
    return max(least, min(most, (W - 12) / n))


def row(y, items, w=None, **kw):
    """a centred row of cells; returns (svg fragment, x0, w)"""
    w = w or cw(len(items))
    x0 = rowx(len(items), w)
    return boxes(x0, y, items, w=w, **kw), x0, w


def arc(x1, x2, y, h=14, color=B, up=True, arrow=False, w=1.5):
    k = -1 if up else 1
    m = ' marker-end="url(#cue-ar-%s)"' % color if arrow and color in ("black", "red", "blue", "gray", "darkgreen", "darkorange", "purple") else ""
    return f'<path d="M{x1:.1f},{y:.1f} C{x1:.1f},{y + k * h:.1f} {x2:.1f},{y + k * h:.1f} {x2:.1f},{y:.1f}" fill="none" stroke="{color}" stroke-width="{w}"{m}/>'


def brace(x1, x2, y, text=None, color=Gy, up=False):
    k = -1 if up else 1
    out = P([(x1, y), (x1, y + 4 * k), (x2, y + 4 * k), (x2, y)], color=color, w=1.2)
    if text:
        out += T((x1 + x2) / 2, y + (16 if not up else -8), text, size=12, color=color)
    return out


def vbars(values, hi=None, labels=None, h=100, top=None, color="#999999", show=True, sub=None, line=None, linecol=Rd):
    """bars with their values written on top; labels under them; hi: index -> colour"""
    hi = hi or {}
    n = len(values); bw = min(30, (W - 20) / n); x0 = (W - n * bw) / 2
    mx = top or max(values) or 1
    base = h - (16 if labels or sub else 4)
    usable = base - 18
    out = []
    for i, v in enumerate(values):
        bh = usable * v / mx; col = hi.get(i)
        out.append(R(x0 + i * bw + 2, base - bh, bw - 4, bh, fill=FILL.get(col, col) if col else "#dddddd", stroke=col or "#999999", sw=1.2 if col else 0.6))
        if show:
            out.append(T(x0 + i * bw + bw / 2, base - bh - 4, _fmt(v), size=12, color=col))
        lb = (labels or sub or [None] * n)[i]
        if lb is not None:
            out.append(T(x0 + i * bw + bw / 2, h - 3, lb, size=12, color=Gy))
    if line is not None:
        y = base - usable * line / mx
        out.append(L(x0 - 2, y, x0 + n * bw + 2, y, color=linecol, w=1.2, dash=True))
    return svg("".join(out), h)


def _fmt(v):
    return str(int(v)) if float(v).is_integer() else f"{v:g}"


def btree(vals, hi=None, h=None, r=11, top=16, dy=34, edges_hi=None, index=False, x_pad=18):
    """a complete binary tree from a level-order list (None for a hole); hi: index -> colour"""
    hi, edges_hi = hi or {}, edges_hi or {}
    n = len(vals); depth = max(1, math.floor(math.log2(n)) + 1)
    pos = []
    for i in range(n):
        d = math.floor(math.log2(i + 1)); k = i + 1 - 2 ** d
        span = (W - 2 * x_pad) / 2 ** d
        pos.append((x_pad + span * (k + 0.5), top + d * dy))
    out = []
    for i in range(1, n):
        if vals[i] is None or vals[(i - 1) // 2] is None:
            continue
        p = (i - 1) // 2
        col = edges_hi.get(i, "#999999")
        out.append(edge(*pos[p], *pos[i], r=r, color=col))
    for i, v in enumerate(vals):
        if v is None:
            continue
        out.append(node(*pos[i], str(v), stroke=hi.get(i, "black"), r=r, size=12 if len(str(v)) < 3 else 11.5 if False else 12))
        if index:
            right = i % 2 == 0
            x, y = pos[i]
            out.append(T(x + r + 2 if right else x - r - 2, y - 7, str(i), size=12, color=Gy, anchor="start" if right else "end"))
    return out, pos, (h or top + (depth - 1) * dy + r + 6)


def hbars(items, h=None, unit=None, x0=None, fmt=None, line=None, linecol=Gy):
    """horizontal bars: items [(name, value, colour)], the value written after each bar; line: a dashed mark at a value"""
    names = max(len(n) for n, _, _ in items)
    x0 = x0 or min(110, 12 + names * 7.2)
    vmax = max([v for _, v, _ in items] + [line or 0])
    tw = max(len(fmt(v) if fmt else _fmt(v)) for _, v, _ in items) * 12 * 0.58 + 8
    unit = unit or (W - x0 - tw) / vmax
    out = []
    for k, (n, v, col) in enumerate(items):
        y = 8 + k * 28
        out.append(T(x0 - 6, y + 15, n, size=12, color=col, anchor="end"))
        out.append(R(x0, y, max(1.5, v * unit), 20, fill=FILL.get(col, "#dddddd"), stroke=col, sw=1))
        out.append(T(x0 + v * unit + 4, y + 15, fmt(v) if fmt else _fmt(v), size=12, color=col, anchor="start"))
    hh = h or 8 + len(items) * 28
    if line is not None:
        out.append(L(x0 + line * unit, 2, x0 + line * unit, hh - 4, color=linecol, w=1.2, dash=True))
    return svg("".join(out), hh)
