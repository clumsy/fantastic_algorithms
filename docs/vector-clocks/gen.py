"""spacetime: three processes as horizontal lines, events as dots with their vector clocks, messages as arrows. The event
b on P2 is concurrent with c on P3: neither vector is below the other, although b's Lamport time is smaller."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(620, 270)
ys = [50, 125, 200]
for i, y in enumerate(ys):
    s.line(60, y, 600, y, color="#999999", arrow=False); s.text(40, y + 5, f"P{i + 1}", size=16, color="gray")
E = {"a": (110, 0, "[1,0,0]"), "s": (200, 0, "[2,0,0]"), "b": (290, 1, "[2,1,0]"), "c": (250, 2, "[0,0,1]"), "t": (360, 2, "[0,0,2]"), "d": (470, 1, "[2,2,2]"), "e": (540, 0, "[3,0,0]")}
s.line(200, 50 + 6, 286, 125 - 6, color="#2962ff", sw=1.5)
s.line(360, 200 - 6, 466, 125 + 6, color="#2962ff", sw=1.5)
for k, (x, p, v) in E.items():
    col = "#d63031" if k in "bc" else "black"
    s.circle(x, ys[p], 6, stroke=col, fill=col)
    s.text(x, ys[p] - 14 if p != 2 else ys[p] + 26, v, size=14, color=col)
s.text(330, 262, "the red events are concurrent: neither vector is below the other", size=15, color="#d63031")
s.save("img/spacetime.svg")
