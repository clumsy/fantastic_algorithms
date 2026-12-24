"""protocol: the three moves of Schnorr's proof between prover and verifier: the commitment t = g^r, the random
challenge c, and the answer s = r + c x, which the verifier checks as g^s = t y^c."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(620, 250)
s.rect(20, 20, 170, 210, stroke="blue", fill="#e8eeff", sw=1.5)
s.rect(430, 20, 170, 210, stroke="darkgreen", fill="#e6f4e6", sw=1.5)
s.text(105, 46, "prover", size=18, color="blue"); s.text(105, 70, "knows x, y = gˣ", size=15, color="blue")
s.text(515, 46, "verifier", size=18, color="darkgreen"); s.text(515, 70, "knows y", size=15, color="darkgreen")
rows = [(108, "random r, t = gʳ", "t", True, ""), (156, "", "c", False, "random c"), (204, "s = r + c·x mod q", "s", True, "check gˢ = t·yᶜ")]
for y, left, label, right, after in rows:
    if left: s.text(105, y + 5, left, size=15, color="blue")
    if after: s.text(515, y + 5, after, size=15, color="darkgreen")
    if right: s.line(195, y, 425, y, color="gray", sw=1.5)
    else: s.line(425, y, 195, y, color="gray", sw=1.5)
    s.text(310, y - 7, label, size=17, color="black", italic=True)
s.save("img/protocol.svg")

# the ali baba cave: a ring-shaped cave with one entrance and a locked door at the back. Peggy goes in by a path
# Victor does not see; he shouts which side she must come out of. Knowing the password she always can; without
# it she is right half the time, so 20 rounds leave her a one-in-a-million chance.
import math
s = SVG(600, 400)
cx, cy, R1, R2 = 300, 160, 120, 80
def arcpath(r, a0, a1):
    p = lambda a: (cx + r * math.cos(a), cy - r * math.sin(a))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if abs(a1 - a0) > math.pi else 0} {0 if a1 > a0 else 1} {x1:.1f},{y1:.1f}"
gap = 0.2
s.parts.append(f'<path d="{arcpath(R1, -math.pi / 2 + gap, 3 * math.pi / 2 - gap)}" fill="none" stroke="black" stroke-width="2"/>')
s.circle(cx, cy, R2, stroke="black", fill="#eeeeee", sw=2)
s.text(cx, cy + 6, "rock", size=16, color="gray")
for sgn in (-1, 1):
    a = -math.pi / 2 + sgn * gap
    x = cx + R1 * math.cos(a)
    s.line(x, cy - R1 * math.sin(a), x, cy + R1 + 45, color="black", arrow=False, sw=2)
s.rect(cx - 6, cy - R1, 12, R1 - R2, stroke="red", fill="#ffe5e5", sw=2)
s.text(cx, cy - R1 - 12, "locked door: opens with the password", size=17, color="red")
s.text(cx - R1 - 22, cy + 6, "A", size=18, italic=True); s.text(cx + R1 + 22, cy + 6, "B", size=18, italic=True)
s.parts.append(f'<path d="{arcpath(100, -math.pi / 2 - 0.05, -math.pi - 0.6)}" fill="none" stroke="blue" stroke-width="2" stroke-dasharray="5,3"/>')
s.text(cx - 140, cy + 86, "Peggy went", size=17, color="blue", anchor="end"); s.text(cx - 140, cy + 108, "in by A", size=17, color="blue", anchor="end")
s.circle(cx, cy + R1 + 30, 9, stroke="darkgreen", fill="white", sw=2)
s.text(cx + 34, cy + R1 + 26, "Victor at the mouth:", size=17, color="darkgreen", anchor="start"); s.text(cx + 34, cy + R1 + 48, "“come out of B!”", size=17, color="darkgreen", anchor="start")
s.text(cx, 368, "without the password she can obey only", size=16, color="gray"); s.text(cx, 390, "if she went in by B: a 1/2 chance per round", size=16, color="gray")
s.save("img/cave.svg")
