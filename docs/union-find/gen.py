"""Islands with signposts. forest: the map with four bridges, and the signposts that union-find keeps for it. chain: the worst
signposts for six islands, and the best. shortcut: the signs from G to the capital, before and after they are corrected."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

r = 19
def link(s, p, q, color="black", arrow=True, sw=1.8):
    (x1, y1), (x2, y2) = p, q; d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; ux, uy = (x2 - x1) / d, (y2 - y1) / d
    s.line(x1 + ux * r, y1 + uy * r, x2 - ux * (r + 1), y2 - uy * (r + 1), color=color, arrow=arrow, sw=sw)
def island(s, p, t, capital=False):
    s.circle(*p, r, stroke="blue" if capital else "black", fill="#dde6ff" if capital else "white", sw=2.2 if capital else 1.4); s.text(p[0], p[1] + 7, Plain(t), size=20, color="blue" if capital else "black")
def signs(s, sign, pos, hot=(), color="black"):
    for v, p in sign.items(): link(s, pos[v], pos[p], color=color if v in hot else "black")
    for v, p in pos.items(): island(s, p, v, v not in sign)

# the four bridges, and what the signposts say after each of them (small joins large)
sign, depth = {}, dict.fromkeys("ABCDEF", 0)
def capital(x):
    while x in sign: x = sign[x]
    return x
bridges = ["AB", "CD", "BD", "EF"]
for a, b in bridges:
    a, b = capital(a), capital(b)
    if depth[a] < depth[b]: a, b = b, a
    sign[b] = a; depth[a] = max(depth[a], depth[b] + 1)
assert sign == {"B": "A", "D": "C", "C": "A", "F": "E"}
s = SVG(620, 262)
land = {"A": (40, 60), "B": (130, 90), "D": (120, 190), "C": (30, 170), "E": (225, 60), "F": (215, 170)}
for a, b in bridges: link(s, land[a], land[b], color="gray", arrow=False, sw=5)
for v, p in land.items(): island(s, p, v)
s.text(125, 250, Plain("the bridges"), size=19, color="gray")
signs(s, sign, {"A": (430, 40), "B": (380, 115), "C": (480, 115), "D": (480, 190), "E": (580, 40), "F": (580, 115)})
s.text(480, 250, Plain("the signposts"), size=19, color="gray")
s.save("img/forest.svg")

s = SVG(620, 176)
line = {c: (30 + k * 56, 100) for k, c in enumerate("FEDCBA")}
signs(s, dict(zip("FEDCB", "EDCBA")), line); s.text(170, 164, Plain("one long chain"), size=19, color="gray")
star = {"A": (500, 30), **{c: (400 + k * 50, 110) for k, c in enumerate("BCDEF")}}
signs(s, dict.fromkeys("BCDEF", "A"), star); s.text(500, 164, Plain("all straight there"), size=19, color="gray")
s.save("img/chain.svg")

s = SVG(620, 330)
old = {"B": "A", "C": "B", "D": "B", "E": "D", "F": "D", "G": "F"}
way = ["G"]
while way[-1] in old: way.append(old[way[-1]])
assert way == list("GFDBA")
signs(s, old, {"A": (100, 28), "B": (100, 98), "C": (45, 168), "D": (150, 168), "E": (95, 238), "F": (200, 238), "G": (200, 306)}, hot=way, color="red")
new = {**old, **dict.fromkeys(way[:-1], "A")}
signs(s, new, {"A": (470, 58), "B": (365, 158), "D": (435, 158), "F": (505, 158), "G": (575, 158), "C": (365, 238), "E": (435, 238)}, hot=way, color="blue")
s.line(265, 150, 320, 150, color="gray", sw=1.8)
s.save("img/shortcut.svg")
