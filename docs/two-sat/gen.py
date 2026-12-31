"""arrows: two boxes for each of the four guests and the two arrows of each rule; the ring at the end of the arrows is blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

RULES = [("Ann", "Bob"), ("-Ann", "Cy"), ("-Bob", "-Cy"), ("-Cy", "Dora"), ("-Dora", "Bob")]
no = lambda x: x[1:] if x[0] == "-" else "-" + x
ARROWS = [(no(a), b) for a, b in RULES] + [(no(b), a) for a, b in RULES]
AT = {"Ann": (50, 108), "Cy": (140, 34), "-Bob": (140, 182), "Dora": (262, 34), "-Dora": (262, 182), "Bob": (384, 34), "-Cy": (384, 182), "-Ann": (474, 108)}


def reach(x):
    seen, todo = {x}, [x]
    while todo:
        y = todo.pop()
        for a, b in ARROWS:
            if a == y and b not in seen: seen.add(b); todo.append(b)
    return seen


true = {x for x in AT if x in reach(no(x))}
assert true == {"Bob", "-Cy", "-Ann"} and all(reach(x) == true for x in true) and reach("Ann") == set(AT)
W, H = 80, 38
s = SVG(524, 218)
for a, b in ARROWS:
    (x1, y1), (x2, y2) = AT[a], AT[b]; dx, dy = x2 - x1, y2 - y1; t = min((W / 2 + 3) / abs(dx) if dx else 9, (H / 2 + 3) / abs(dy) if dy else 9)
    s.line(x1 + dx * t, y1 + dy * t, x2 - dx * t, y2 - dy * t, color="blue" if {a, b} <= true else "#777777", sw=2.2 if {a, b} <= true else 1.6)
for x, (cx, cy) in AT.items(): on = x in true; s.rect(cx - W / 2, cy - H / 2, W, H, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2.2 if on else 1.4); s.text(cx, cy + 7, Plain(x.replace("-", "no ")), size=18)
s.save("img/arrows.svg")
