"""paths: Durand-Kerner on a degree-7 polynomial with known roots. The seven guesses start evenly on Fujiwara's
circle (grey) and each traces a path, one dot per iteration, to the root it ends at (red crosses)."""
import sys, math, cmath
sys.path.insert(0, "../tools")
from svg import SVG

roots = [1.2 + 0.8j, 1.2 - 0.8j, -1.0 + 0.3j, -0.4 - 1.1j, 0.2 + 1.4j, -1.5 - 0.6j, 0.5]
c = [1]
for r in roots:
    c = [a - r * b for a, b in zip(c + [0], [0] + c)]
n = len(roots)
rad = 2 * max(abs(c[i]) ** (1 / i) for i in range(1, n + 1))
z = [rad * cmath.exp(1j * (2 * math.pi * k / n + 0.4)) for k in range(n)]
def p(x):
    v = 0
    for a in c: v = v * x + a
    return v
paths = [[q] for q in z]
for it in range(60):
    nz = []
    for i, zi in enumerate(z):
        den = 1
        for j, zj in enumerate(z):
            if j != i: den *= zi - zj
        nz.append(zi - p(zi) / den)
    z = nz
    for i in range(n): paths[i].append(z[i])
    if max(abs(p(q)) for q in z) < 1e-13: break
iters = len(paths[0]) - 1
for q in z: assert min(abs(q - r) for r in roots) < 1e-9
S, CX, CY = 300 / (2 * rad), 210, 185
X = lambda q: CX + q.real * S * 1.0
Y = lambda q: CY - q.imag * S * 1.0
s = SVG(700, 390)
s.parts.append(f'<circle cx="{CX}" cy="{CY}" r="{rad * S:.1f}" fill="none" stroke="gray" stroke-dasharray="4 3"/>')
s.line(CX - rad * S - 10, CY, CX + rad * S + 10, CY, color="#bbbbbb", arrow=False); s.line(CX, CY - rad * S - 10, CX, CY + rad * S + 10, color="#bbbbbb", arrow=False)
cols = ["#d63031", "#2962ff", "#27ae60", "#e67e22", "#8e44ad", "#8b4513", "#7f8c8d"]
for i, path in enumerate(paths):
    pts = " ".join(f"{X(q):.1f},{Y(q):.1f}" for q in path)
    s.parts.append(f'<polyline points="{pts}" fill="none" stroke="{cols[i]}" stroke-width="1.3"/>')
    for q in path[:12]: s.parts.append(f'<circle cx="{X(q):.1f}" cy="{Y(q):.1f}" r="2" fill="{cols[i]}"/>')
    s.circle(X(path[0]), Y(path[0]), 4, stroke=cols[i], fill="white")
for r in roots:
    x, y = X(r), Y(r)
    s.line(x - 5, y - 5, x + 5, y + 5, color="black", arrow=False, sw=2); s.line(x - 5, y + 5, x + 5, y - 5, color="black", arrow=False, sw=2)
s.text(CX, CY + rad * S + 30, f"start on |z| = {rad:.2f}, the Fujiwara bound", size=12, color="gray")
TX = 470
s.text(TX, 60, f"degree {n}, {iters} iterations", size=13, anchor="start")
s.text(TX, 84, "open circles: starting guesses", size=12, color="gray", anchor="start")
s.text(TX, 104, "dots: the first 12 iterations", size=12, color="gray", anchor="start")
s.text(TX, 124, "crosses: the true roots", size=12, color="gray", anchor="start")
s.text(TX, 160, "each guess moves by p(z) divided by", size=12, anchor="start")
s.text(TX, 180, "the product of its distances to the", size=12, anchor="start")
s.text(TX, 200, "other guesses, which push each other", size=12, anchor="start")
s.text(TX, 220, "apart instead of onto one root", size=12, anchor="start")
s.save("img/paths.svg")
print(iters, round(rad, 3))
