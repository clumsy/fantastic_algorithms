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
    s.text(310, y - 7, label, size=17, color="black")
s.save("img/protocol.svg")
