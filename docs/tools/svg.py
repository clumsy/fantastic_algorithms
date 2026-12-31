"""Tiny SVG writer for figures Graphviz can't lay out nicely.

Matches the Graphviz look used elsewhere: Times font, thin black strokes,
red/blue highlights, filled triangular arrowheads. The maths in the labels is
typeset by mathlabel.py: SVG.text takes "log2(1/eps) from 2 to 9", or Tex(...) and
Plain(...) where the label itself has to say what is maths. All labels are drawn as
outlines, so they don't depend on the reader's fonts.
"""

import math
import re

from mathlabel import label, Plain, Tex  # noqa: F401  (Tex and Plain for the gen.py files)

COLORS = {"black": "black", "red": "red", "blue": "blue", "gray": "#999999"}


class SVG:
    def __init__(self, width, height):
        self.w, self.h = width, height
        self.parts = []

    def rect(self, x, y, w, h, stroke="black", fill="none", dash=False, sw=1):
        d = ' stroke-dasharray="5,2"' if dash else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{COLORS.get(fill, fill)}" '
            f'stroke="{COLORS.get(stroke, stroke)}" stroke-width="{sw}"{d}/>'
        )

    def circle(self, cx, cy, r, stroke="black", fill="none", dash=False, sw=1):
        d = ' stroke-dasharray="5,2"' if dash else ""
        self.parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{COLORS.get(fill, fill)}" '
            f'stroke="{COLORS.get(stroke, stroke)}" stroke-width="{sw}"{d}/>'
        )

    def text(self, x, y, t, size=14, color="black", anchor="middle", italic=False, mono=False, rotate=0):
        t = label(x, y, t, size, COLORS.get(color, color), anchor, "mono" if mono else "times", italic)
        self.parts.append(f'<g transform="rotate({rotate} {x} {y})">{t}</g>' if rotate else t)

    def line(self, x1, y1, x2, y2, color="black", dash=False, arrow=True, sw=1):
        self.path(f"M{x1},{y1} L{x2},{y2}", color, dash, arrow, sw)

    def path(self, d, color="black", dash=False, arrow=True, sw=1):
        da = ' stroke-dasharray="5,2"' if dash else ""
        c = COLORS.get(color, color)
        curve = _split_last_cubic(d) if arrow else None
        if curve:
            # A marker follows the tangent at the very end of a curve, which is
            # often perpendicular to the target. Stop the curve where the
            # arrowhead begins and point the head from there to the tip, so it
            # follows the direction the curve actually arrives from.
            d, base, tip = curve
            self.parts.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"{da}/>')
            self.parts.append(_arrowhead(base, tip, c))
            return
        ends = re.fullmatch(r"M([-\d.e]+),([-\d.e]+) L([-\d.e]+),([-\d.e]+)", d) if arrow and color not in COLORS else None
        if ends:                                 # only the colours above have a marker: draw the head here, and stop the line where it begins
            x1, y1, x2, y2 = map(float, ends.groups()); n = math.hypot(x2 - x1, y2 - y1) or 1
            base = (x2 - ARROW_LEN * (x2 - x1) / n, y2 - ARROW_LEN * (y2 - y1) / n)
            self.parts.append(f'<path d="M{x1:g},{y1:g} L{base[0]:.2f},{base[1]:.2f}" fill="none" stroke="{c}" stroke-width="{sw}"{da}/>')
            self.parts.append(_arrowhead(base, (x2, y2), c))
            return
        m = f' marker-end="url(#arrow-{color})"' if arrow else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"{da}{m}/>')

    def save(self, filename):
        defs = "".join(
            f'<marker id="arrow-{name}" viewBox="0 0 10 10" refX="10" refY="5" '
            f'markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{c}" stroke="{c}"/></marker>'
            for name, c in COLORS.items()
        )
        with open(filename, "w") as f:
            f.write(
                f'<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n'
                f'<svg width="{self.w}pt" height="{self.h}pt" viewBox="0 0 {self.w} {self.h}" '
                f'xmlns="http://www.w3.org/2000/svg">\n<defs>{defs}</defs>\n'
                + "\n".join(self.parts)
                + "\n</svg>\n"
            )


ARROW_LEN, ARROW_HALF = 9.0, 4.5             # the same size as the line markers


def _bezier(p, t):
    """Point at t on a cubic Bezier, and the control points of its [0, t] part."""
    a = [(1 - t) * p[i][k] + t * p[i + 1][k] for i in range(3) for k in range(2)]
    a = [(a[0], a[1]), (a[2], a[3]), (a[4], a[5])]
    b = [((1 - t) * a[i][0] + t * a[i + 1][0], (1 - t) * a[i][1] + t * a[i + 1][1]) for i in range(2)]
    e = ((1 - t) * b[0][0] + t * b[1][0], (1 - t) * b[0][1] + t * b[1][1])
    return e, [p[0], a[0], b[0], e]


def _split_last_cubic(d):
    """If d ends with an absolute cubic segment, cut it ARROW_LEN short of its end.

    Returns (new d, base of the arrowhead, tip) or None for other paths."""
    tokens = re.findall(r"[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?", d)
    if not tokens or any(t.isalpha() and t not in "MLC" for t in tokens):
        return None
    cmds, i = [], 0
    while i < len(tokens):
        if tokens[i].isalpha():
            cmds.append([tokens[i]]); i += 1
        else:
            cmds[-1].append(float(tokens[i])); i += 1
    if len(cmds) < 2 or cmds[-1][0] != "C" or len(cmds[-1]) != 7:
        return None
    prev = cmds[-2][-2:]
    p = [tuple(prev), tuple(cmds[-1][1:3]), tuple(cmds[-1][3:5]), tuple(cmds[-1][5:7])]
    tip = p[3]
    lo, hi = 0.0, 1.0                             # find t with |B(t) - tip| = ARROW_LEN
    if math.dist(p[0], tip) <= ARROW_LEN:
        return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if math.dist(_bezier(p, mid)[0], tip) > ARROW_LEN: lo = mid
        else: hi = mid
    base, part = _bezier(p, lo)
    head = d[: d.rindex("C")]
    new = head + "C" + " ".join(f"{x:.2f},{y:.2f}" for x, y in part[1:])
    return new, base, tip


def _arrowhead(base, tip, color):
    ux, uy = tip[0] - base[0], tip[1] - base[1]
    n = math.hypot(ux, uy) or 1
    ux, uy = ux / n, uy / n
    bx, by = tip[0] - ARROW_LEN * ux, tip[1] - ARROW_LEN * uy
    pts = [tip, (bx - ARROW_HALF * uy, by + ARROW_HALF * ux), (bx + ARROW_HALF * uy, by - ARROW_HALF * ux)]
    return f'<path d="M{pts[0][0]:.2f},{pts[0][1]:.2f} L{pts[1][0]:.2f},{pts[1][1]:.2f} L{pts[2][0]:.2f},{pts[2][1]:.2f} z" fill="{color}" stroke="{color}"/>'
