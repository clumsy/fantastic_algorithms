"""Tiny SVG writer for figures Graphviz can't lay out nicely.

Matches the Graphviz look used elsewhere: Times font, thin black strokes,
red/blue highlights, filled triangular arrowheads.
"""

from html import escape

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

    def text(self, x, y, t, size=14, color="black", anchor="middle", italic=False, raw=False):
        style = ' font-style="italic"' if italic else ""
        body = t if raw else escape(str(t))
        self.parts.append(
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Times,serif" '
            f'font-size="{size}" fill="{COLORS.get(color, color)}"{style}>{body}</text>'
        )

    def line(self, x1, y1, x2, y2, color="black", dash=False, arrow=True, sw=1):
        self.path(f"M{x1},{y1} L{x2},{y2}", color, dash, arrow, sw)

    def path(self, d, color="black", dash=False, arrow=True, sw=1):
        da = ' stroke-dasharray="5,2"' if dash else ""
        m = f' marker-end="url(#arrow-{color})"' if arrow else ""
        self.parts.append(
            f'<path d="{d}" fill="none" stroke="{COLORS.get(color, color)}" stroke-width="{sw}"{da}{m}/>'
        )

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
                f'<rect width="100%" height="100%" fill="white"/>\n'
                + "\n".join(self.parts)
                + "\n</svg>\n"
            )
