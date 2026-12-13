"""edges: a ramp repeated as the DFT sees it (periodic: a jump at every edge) and as the DCT sees it (mirrored: no jump).
basis: the first six DCT-II cosines for N = 8, each sampled at the 8 points."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(640, 300)
def ramp(x0, y0, w, h, mirror, title):
    pts = []
    for rep in range(3):
        for j in range(17):
            t = j / 16
            v = t if not mirror or rep % 2 == 0 else 1 - t
            pts.append((x0 + (rep + t) * w, y0 + h - v * h))
    s.parts.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="none" stroke="#2962ff" stroke-width="2"/>')
    s.rect(x0 + w, y0 - 6, w, h + 12, stroke="#999999", fill="none", dash=True)
    s.text(x0 + 1.5 * w, y0 + h + 28, title, size=15, color="gray")
ramp(20, 20, 90, 90, False, "DFT: repeated, jumps")
ramp(340, 20, 90, 90, True, "DCT: mirrored, no jumps")
for k in range(6):
    x0 = 20 + k * 103
    s.line(x0, 230, x0 + 88, 230, color="#cccccc", arrow=False)
    for j in range(8):
        v = math.cos(math.pi * k * (2 * j + 1) / 16)
        x = x0 + 5 + j * 11
        s.rect(x, 230 - max(v, 0) * 40, 8, abs(v) * 40, stroke="#2962ff" if v >= 0 else "#d63031", fill="#dde6ff" if v >= 0 else "#ffdddd")
    s.text(x0 + 44, 292, f"k = {k}", size=14, color="gray")
s.save("img/dct.svg")
