"""phase: the value b - <a, s> on the line of residues modulo q, divided into t = 8 slots of width delta = q / t,
one per plaintext. A fresh ciphertext of 3 sits near the centre of slot 3 with a narrow error (blue); the sum of
many ciphertexts of total 5 has a wider error (orange); once the error passes half a slot (red), rounding
decodes the wrong number."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(620, 200)
x0, W, base = 20, 580, 150
t = 8; d = W / t
s.line(x0, base, x0 + W, base, arrow=False, sw=1.5)
for k in range(t + 1):
    s.line(x0 + k * d, base - 6, x0 + k * d, base + 6, color="gray", arrow=False)
for k in range(t):
    s.text(x0 + (k + 0.5) * d, base + 26, str(k), size=17, color="gray")
    s.line(x0 + (k + 0.5) * d, base - 3, x0 + (k + 0.5) * d, base + 3, arrow=False)
def bell(c, sd, col, h):
    pts = []
    for i in range(-120, 121):
        x = c + i / 120 * 4 * sd
        pts.append(f"{x:.1f},{base - h * math.exp(-((x - c) / sd) ** 2 / 2):.1f}")
    s.parts.append(f'<polyline points="{" ".join(pts)}" fill="{col}" fill-opacity="0.25" stroke="{col}" stroke-width="1.8"/>')
bell(x0 + 3.5 * d, 5, "#2962ff", 110)
bell(x0 + 5.5 * d, 18, "#e67e22", 70)
bell(x0 + 1.5 * d, 40, "#d63031", 40)
s.text(x0 + 3.5 * d, 28, "fresh", size=16, color="#2962ff")
s.text(x0 + 5.5 * d, 68, "sum of many", size=16, color="#e67e22")
s.text(x0 + 1.5 * d, 98, "too much noise", size=16, color="#d63031")
s.text(x0 + W / 2, 196, "b − ⟨a, s⟩ modulo q, in t slots of width q / t", size=15, color="gray")
s.save("img/phase.svg")
