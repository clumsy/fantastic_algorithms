"""protocol: the three moves of the proof with small numbers, powers of 4 on a clock with 23 hours: Peggy's secret is 7, she
thinks of 5 and sends 12, Victor asks 3, she answers 4, and he checks that both ways lead to 3."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

x, r, c = 7, 5, 3
L = [pow(4, k, 23) for k in range(1, 12)]; y, first, answer = L[x - 1], L[r - 1], (r + c * x) % 11
assert L == [4, 16, 18, 3, 12, 2, 8, 9, 13, 6, 1] and (y, first, answer) == (8, 12, 4) and pow(4, answer, 23) == first * y ** c % 23 == 3
s = SVG(660, 290)
s.rect(10, 14, 210, 262, stroke="blue", fill="#e8eeff", sw=1.5)
s.rect(440, 14, 210, 262, stroke="darkgreen", fill="#e6f4e6", sw=1.5)
s.text(115, 44, Plain("Peggy, secret 7"), size=19, color="blue")
s.text(545, 44, Plain("Victor, knows 8"), size=19, color="darkgreen")
rows = [(110, "thinks of 5", "12", True, ""), (170, "", "question 3", False, "asks at random"), (230, "5 + 3 \u00b7 7 = 26, so 4", "answer 4", True, "number 4 is 3,")]
for y, left, label, right, after in rows:
    if left: s.text(115, y + 6, Plain(left), size=18, color="blue")
    if after: s.text(545, y + 6 - (12 if y == 230 else 0), Plain(after), size=18, color="darkgreen")
    if y == 230: s.text(545, y + 18, Plain("12 \u00b7 8 \u00b7 8 \u00b7 8 is 3"), size=18, color="darkgreen")
    if right: s.line(226, y, 434, y, color="gray", sw=1.5)
    else: s.line(434, y, 226, y, color="gray", sw=1.5)
    s.text(330, y - 9, Plain(label), size=19, color="black")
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
s.text(cx, 368, "without the password she can obey only", size=16, color="gray"); s.text(cx, 390, "if she went in by B, so half the time", size=16, color="gray")
s.save("img/cave.svg")
