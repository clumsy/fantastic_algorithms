"""counter: two replicas of a grow-only counter, one entry per replica. They count separately while apart; the merge
takes the larger value of every entry, so the merged state is the same whichever side merges, and merging twice changes
nothing."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

s = SVG(640, 230)
def state(x, y, a, b, col, label):
    s.rect(x, y, 120, 50, stroke=col, fill="white", sw=1.5)
    s.text(x + 30, y + 31, str(a), size=18, color=col); s.text(x + 90, y + 31, str(b), size=18, color=col)
    s.line(x + 60, y + 6, x + 60, y + 44, color="#cccccc", arrow=False)
    s.text(x + 60, y - 8, label, size=16, color="gray")
state(26, 40, 2, 0, "#2962ff", "Ann: door A, door B")
state(26, 150, 2, 0, "#d63031", "Bob: door A, door B")
state(240, 40, 5, 0, "#2962ff", "three more at A")
state(240, 150, 2, 4, "#d63031", "four more at B")
state(490, 95, 5, 4, "darkgreen", "both, after the call")
s.line(146, 65, 240, 65, color="gray"); s.line(146, 175, 240, 175, color="gray")
s.line(360, 65, 490, 110, color="gray"); s.line(360, 175, 490, 130, color="gray")
s.text(550, 175, Plain("5 + 4 = 9"), size=17, color="darkgreen")
s.text(415, 215, "the larger one for each door", size=16, color="gray")
s.save("img/counter.svg")
