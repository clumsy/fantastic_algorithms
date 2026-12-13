"""flow: Alice blinds her items with a, Bob adds b; Bob blinds his with b and Alice adds a. Items both hold meet as the
same doubly blinded value (green); the others never match, and no singly blinded value can be checked against a guess."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(640, 250)
A = ["carol", "dave", "erin"]; B = ["dave", "frank", "erin", "gus"]
C = {"dave": 82, "erin": 150}
s.text(110, 22, "Alice's items", size=16, color="blue"); s.text(530, 22, "Bob's items", size=16, color="darkred")
s.text(240, 22, "H(x)ᵃ", size=15, color="gray"); s.text(400, 22, "H(y)ᵇ", size=15, color="gray"); s.text(320, 244, "both exponents: H(·)ᵃᵇ, compared by Alice", size=14, color="gray")
for i, x in enumerate(A):
    y = 55 + i * 50; com = x in B
    s.text(110, y + 5, x, size=16, color="blue")
    s.line(150, y, 205, y, color="gray", arrow=True)
    s.rect(205, y - 13, 70, 26, stroke="blue", fill="#e8eeff"); s.text(240, y + 5, f"a·{x[0]}", size=13, color="blue")
    if com: cy = C[x]; s.line(275, y, 306, cy, color="darkgreen", arrow=False, sw=2)
    else: s.line(275, y, 300, y, color="#bbbbbb", arrow=False)
for j, x in enumerate(B):
    y = 55 + j * 42; com = x in A
    s.text(530, y + 5, x, size=16, color="darkred")
    s.line(490, y, 435, y, color="gray", arrow=True)
    s.rect(365, y - 13, 70, 26, stroke="darkred", fill="#ffeaea"); s.text(400, y + 5, f"b·{x[0]}", size=13, color="darkred")
    if com: cy = C[x]; s.line(365, y, 334, cy, color="darkgreen", arrow=False, sw=2)
    else: s.line(365, y, 340, y, color="#bbbbbb", arrow=False)
s.circle(320, 82, 14, stroke="darkgreen", fill="#e6f4e6", sw=2); s.text(320, 87, "d", size=14, color="darkgreen")
s.circle(320, 150, 14, stroke="darkgreen", fill="#e6f4e6", sw=2); s.text(320, 155, "e", size=14, color="darkgreen")
s.save("img/flow.svg")
