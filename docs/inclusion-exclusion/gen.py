"""venn: 30 children in three overlapping circles, each child in one part; the parts add up to the lists of the post."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

part = {"F": 7, "S": 5, "M": 5, "FS": 6, "FM": 3, "SM": 2, "FSM": 2}
on = lambda g: sum(n for p, n in part.items() if set(g) <= set(p))
assert [on(g) for g in ("F", "S", "M", "FS", "FM", "SM", "FSM")] == [18, 15, 12, 8, 5, 4, 2] and sum(part.values()) == 30
s = SVG(520, 330)
C = {"F": (205, 122), "S": (315, 122), "M": (260, 212)}
for k, col in (("F", "blue"), ("S", "darkorange"), ("M", "purple")):
    s.parts.append(f'<circle cx="{C[k][0]}" cy="{C[k][1]}" r="100" fill="{col}" fill-opacity="0.08" stroke="{col}" stroke-width="2.2"/>')
for p, (x, y) in {"F": (150, 102), "S": (370, 102), "M": (260, 276), "FS": (260, 82), "FM": (194, 192), "SM": (326, 192), "FSM": (260, 154)}.items():
    s.text(x, y + 8, Plain(str(part[p])), size=24)
s.text(58, 60, Plain("football"), size=20, color="blue")
s.text(468, 60, Plain("swimming"), size=20, color="darkorange")
s.text(400, 290, Plain("music"), size=20, color="purple")
s.save("img/venn.svg")
