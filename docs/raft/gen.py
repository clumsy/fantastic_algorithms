"""logs: the logs of five servers, each box an entry labelled with its term. Ann, who leads in term 3, has copied entry 5 to
two followers, so with its own copy a majority of three stores it and it is committed; entry 6 is on the leader alone.
Emil missed entries and Dora holds a stale entry from term 2, which the leader will overwrite."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

logs = [("Ann leads", [1, 1, 2, 3, 3, 3]), ("Bob", [1, 1, 2, 3, 3]), ("Cem", [1, 1, 2, 3, 3]), ("Dora", [1, 1, 2, 2]), ("Emil", [1, 1])]
cols = {1: ("#2962ff", "#e8eeff"), 2: ("#e67e22", "#fff1e0"), 3: ("darkgreen", "#e6f4e6")}
s = SVG(520, 260)
for k in range(6): s.text(130 + k * 56, 22, str(k + 1), size=16, color="gray")
for r, (name, lg) in enumerate(logs):
    y = 36 + r * 42
    s.text(92, y + 22, name, size=18, color="black" if r else "darkgreen", anchor="end")
    for k, t in enumerate(lg):
        stale = r == 3 and k == 3
        c, f = ("#d63031", "#ffdddd") if stale else cols[t]
        s.rect(104 + k * 56, y, 52, 32, stroke=c, fill=f, sw=1.5)
        s.text(130 + k * 56, y + 22, str(t), size=18, color=c)
x = 104 + 5 * 56 - 2
s.line(x, 30, x, 250, color="darkgreen", dash=True, arrow=False)
s.text(x - 6, 248, "counts", size=18, color="darkgreen", anchor="end")
s.save("img/logs.svg")
