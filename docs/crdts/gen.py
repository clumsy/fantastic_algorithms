"""counter: two replicas of a grow-only counter, one entry per replica. They count separately while apart; the merge
takes the larger value of every entry, so the merged state is the same whichever side merges, and merging twice changes
nothing."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(620, 230)
def state(x, y, a, b, col, label):
    s.rect(x, y, 120, 50, stroke=col, fill="white", sw=1.5)
    s.text(x + 30, y + 31, str(a), size=18, color=col); s.text(x + 90, y + 31, str(b), size=18, color=col)
    s.line(x + 60, y + 6, x + 60, y + 44, color="#cccccc", arrow=False)
    s.text(x + 60, y - 8, label, size=14, color="gray")
state(20, 40, 2, 0, "#2962ff", "replica A: entries a, b")
state(20, 150, 2, 0, "#d63031", "replica B: entries a, b")
state(240, 40, 5, 0, "#2962ff", "A counts 3")
state(240, 150, 2, 4, "#d63031", "B counts 4")
state(470, 95, 5, 4, "darkgreen", "both after merging")
s.line(140, 65, 240, 65, color="gray"); s.line(140, 175, 240, 175, color="gray")
s.line(360, 65, 470, 110, color="gray"); s.line(360, 175, 470, 130, color="gray")
s.text(530, 175, "value 9 = 5 + 4", size=15, color="darkgreen")
s.text(415, 215, "max of each entry", size=14, color="gray")
s.save("img/counter.svg")
