import sys
sys.path.insert(0, "../tools")
from svg import SVG

X1, Y1 = 11, 4


def line(x0, y0, x1, y1):
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err, out = dx + dy, []
    while True:
        out.append((x0, y0, err))
        if (x0, y0) == (x1, y1): return out
        e2 = 2 * err
        if e2 >= dy: err += dy; x0 += sx
        if e2 <= dx: err += dx; y0 += sy


def by_the_text(dx, dy):
    """the rule the text explains: the error grows by dy, and past half of dx the pixel moves up a row and dx comes off"""
    y = err = 0
    out = [(0, 0, 0)]
    for x in range(1, dx + 1):
        err += dy
        if 2 * err > dx: y += 1; err -= dx
        out.append((x, y, err))
    return out


pts = by_the_text(X1, Y1)
assert [p[:2] for p in pts] == [p[:2] for p in line(0, 0, X1, Y1)]      # the same pixels as the version for all directions
C = 40
X0, Y0 = 30, 20
H = Y0 + (Y1 + 1) * C + 40
s = SVG(X0 + (X1 + 1) * C + 20, H)
cy = lambda y: Y0 + (Y1 - y) * C
for x in range(X1 + 1):
    for y in range(Y1 + 1):
        on = any(px == x and py == y for px, py, _ in pts)
        s.rect(X0 + x * C, cy(y), C, C, stroke="#bbbbbb", fill="#cfd8ff" if on else "white")
for x, y, e in pts:
    s.text(X0 + x * C + C / 2, cy(y) + C / 2 + 4, e, size=11, color="blue")
s.line(X0 + C / 2, cy(0) + C / 2, X0 + X1 * C + C / 2, cy(Y1) + C / 2, color="red", arrow=False, sw=1.5)
for x in range(X1 + 1):
    s.text(X0 + x * C + C / 2, H - 14, x, size=11, color="gray")
s.save("img/line.svg")
print(pts)
