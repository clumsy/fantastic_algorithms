"""noise: the mistake in a locked bit when eight are multiplied in pairs (it is multiplied at every step) and one after another
with a fresh one on the right (it is only added to), on a log scale, against the limit where decryption starts to fail. The
values are those measured by the post's tests."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

tree = [(0, 170), (1, 4878), (2, 914731), (3, 143660338)]
chain = [(0, 170), (6, 15107), (12, 24449), (18, 34497), (24, 46354)]
limit = 134217728
s = SVG(600, 263)
X = lambda k: 70 + k * 20; Y = lambda v: 220 - math.log10(v) / 9 * 200
s.line(70, 220, 570, 220, color="gray", arrow=False); s.line(70, 20, 70, 220, color="gray", arrow=False)
for e in range(0, 10, 2):
    s.line(66, Y(10 ** e), 70, Y(10 ** e), color="gray", arrow=False); s.text(60, Y(10 ** e) + 5, f"10^{e}" if e else "1", size=15, color="gray", anchor="end")
for k in (0, 6, 12, 18, 24):
    s.text(X(k), 240, str(k), size=15, color="gray")
s.text(320, 258, "steps", size=16, color="gray")
s.line(70, Y(limit), 570, Y(limit), color="red", dash=True, arrow=False); s.text(565, Y(limit) - 8, "above this it can't be opened", size=16, color="red", anchor="end")
for pts, col, lab in ((tree, "#d63031", "balanced tree"), (chain, "#2962ff", "chain with fresh right operands")):
    s.parts.append('<polyline points="' + " ".join(f"{X(k)},{Y(v):.1f}" for k, v in pts) + f'" fill="none" stroke="{col}" stroke-width="2.5"/>')
    for k, v in pts: s.circle(X(k), Y(v), 4, stroke=col, fill=col)
s.text(X(3) + 10, Y(143660338) + 22, "in pairs", size=17, color="#d63031", anchor="start")
s.text(X(24) - 4, Y(46354) - 12, "one after another", size=17, color="#2962ff", anchor="end")
s.save("img/noise.svg")
