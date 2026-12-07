"""Mariani-Silver subdivision on a 120 x 90 view of the Mandelbrot set (max 200 iterations): the rectangles whose
border had a single escape count and were filled without computing their interior (outlined), over the image
in gray levels by count, black inside the set. Pixels computed are counted in the caption."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

W, H, MAXIT = 120, 90, 200
x0, y0, w = -2.2, -1.2, 3.2
sc = w / W


def count(i, j):
    cx, cy = x0 + (i + 0.5) * sc, y0 + (j + 0.5) * sc
    q = (cx - 0.25) ** 2 + cy * cy
    if q * (q + cx - 0.25) <= 0.25 * cy * cy or (cx + 1) ** 2 + cy * cy <= 1 / 16: return MAXIT
    x = y = 0.0
    for n in range(MAXIT):
        x, y = x * x - y * y + cx, 2 * x * y + cy
        if x * x + y * y > 65536: return n + 1
    return MAXIT


out, filled = {}, []
def get(i, j):
    if (i, j) not in out: out[(i, j)] = count(i, j)
    return out[(i, j)]


def rect(i0, j0, i1, j1):
    v = get(i0, j0)
    border = [(i, j0) for i in range(i0, i1 + 1)] + [(i, j1) for i in range(i0, i1 + 1)] + [(i0, j) for j in range(j0, j1 + 1)] + [(i1, j) for j in range(j0, j1 + 1)]
    if all(get(*p) == v for p in border):
        filled.append((i0, j0, i1, j1, v)); return
    if i1 - i0 < 4 or j1 - j0 < 4:
        for j in range(j0, j1 + 1):
            for i in range(i0, i1 + 1): get(i, j)
        return
    im, jm = (i0 + i1) // 2, (j0 + j1) // 2
    rect(i0, j0, im, jm); rect(im, j0, i1, jm); rect(i0, jm, im, j1); rect(im, jm, i1, j1)


rect(0, 0, W - 1, H - 1)
computed = len(out)
P = 4
s = SVG(W * P + 20, H * P + 34)
grid = dict(out)
for i0, j0, i1, j1, v in filled:                # the interiors filled from their borders
    for j in range(j0 + 1, j1):
        for i in range(i0 + 1, i1): grid[(i, j)] = v
lum = lambda v: 0 if v == MAXIT else 255 - 25 * min(8, int(8 * math.log(v) / math.log(60)))   # 9 grey levels
for j in range(H):                              # one rectangle per run of equal grey in a row
    i = 0
    while i < W:
        g, k = lum(grid[(i, j)]), i
        while k + 1 < W and lum(grid[(k + 1, j)]) == g: k += 1
        if g < 255: s.parts.append(f'<rect x="{10 + i * P}" y="{10 + j * P}" width="{(k - i + 1) * P}" height="{P + 0.6}" fill="rgb({g},{g},{g})"/>')
        i = k + 1
for col, inside in (("red", True), ("blue", False)):  # one path per colour for the outlines
    d = "".join(f"M{10 + i0 * P},{10 + j0 * P}h{(i1 - i0 + 1) * P}v{(j1 - j0 + 1) * P}h{-(i1 - i0 + 1) * P}z" for i0, j0, i1, j1, v in filled if (v == MAXIT) == inside and i1 - i0 >= 4 and j1 - j0 >= 4)
    s.parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.8"/>')
s.text(10 + W * P / 2, H * P + 28, f"{computed:,} of {W * H:,} pixels computed; outlined: filled from the border (red inside, blue outside)", size=10, color="gray")
s.save("img/subdivision.svg")
print(computed, W * H)
