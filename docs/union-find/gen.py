"""companies: union-find as companies with a chain of command. Each person reports to a boss, the chief at the top
stands for the company, and merging two companies is one chief starting to report to the other. find(7) climbs
7 -> 6 -> 4 -> 2 -> 0; afterwards everyone on that chain reports straight to the chief."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

parent = {0: 0, 1: 0, 2: 0, 3: 2, 4: 2, 5: 3, 6: 4, 7: 6, 8: 8, 9: 8, 10: 9}
def chain(x):
    c = [x]
    while parent[c[-1]] != c[-1]: c.append(parent[c[-1]])
    return c
assert chain(7) == [7, 6, 4, 2, 0]
P = {0: (150, 40), 1: (80, 110), 2: (200, 110), 3: (150, 180), 4: (250, 180), 5: (150, 250), 6: (250, 250), 7: (330, 250),
     8: (480, 40), 9: (480, 110), 10: (480, 180)}
s = SVG(640, 330)
def draw(par, red, dx=0):
    for v, p in par.items():
        if p != v:
            (x1, y1), (x2, y2) = P[v], P[p]
            d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; ux, uy = (x2 - x1) / d, (y2 - y1) / d
            s.line(x1 + dx + ux * 18, y1 + uy * 18, x2 + dx - ux * 18, y2 - uy * 18, color="red" if v in red else "gray", sw=2 if v in red else 1.2)
    for v, (x, y) in P.items():
        s.circle(x + dx, y, 17, stroke="red" if v in red else ("darkgreen" if par[v] == v else "black"), fill="white", sw=2 if par[v] == v or v in red else 1.3)
        s.text(x + dx, y + 6, v, size=17)
red = set(chain(7)[:-1])
draw(parent, red)
s.line(480 - 17, 40, 150 + 17, 40, color="darkorange", sw=2, dash=True)
s.text(315, 30, "merge: chief 8 reports to chief 0", size=15, color="darkorange")
s.text(200, 300, "find(7) climbs to the chief: 7, 6, 4, 2, 0", size=16, color="red")
s.text(200, 322, "then 7, 6 and 4 report to 0 directly", size=16, color="gray")
s.save("img/companies.svg")
print("chain", chain(7))
