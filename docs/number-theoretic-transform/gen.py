"""roots: the powers of 3 modulo 17 placed around a circle, as the complex roots of unity are: 3 has order 16, so its
powers run through every nonzero residue; every other one (the powers of 9, blue) has order 8, every fourth (red) order 4,
exactly as the FFT's halving needs."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(320, 320)
cx, cy, R = 160, 160, 118
s.circle(cx, cy, R, stroke="#cccccc")
for k in range(16):
    v = pow(3, k, 17); a = 2 * math.pi * k / 16 - math.pi / 2
    x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    col = "#d63031" if k % 4 == 0 else "#2962ff" if k % 2 == 0 else "#555555"
    s.circle(x, y, 15, stroke=col, fill="white", sw=2 if k % 2 == 0 else 1)
    s.text(x, y + 5, str(v), size=14, color=col)
    s.text(cx + (R - 34) * math.cos(a), cy + (R - 34) * math.sin(a) + 4, f"3^{k}" if k else "1", size=11, color="#999999")
s.save("img/roots.svg")
