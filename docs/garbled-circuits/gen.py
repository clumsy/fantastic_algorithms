"""gate: the four locked boxes for "do both say yes?". Each is locked with one password of Alice and one of Bob and holds
the password for the answer. They are sorted by the last digits of the passwords, and Bob, with fox0 and ink0, opens 00."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

alice, bob, answer = {0: "owl1", 1: "fox0"}, {0: "ink0", 1: "tea1"}, {0: "sand", 1: "moon"}
held = (alice[1], bob[0])                      # Alice says yes, Bob says no
boxes = sorted((a[-1] + b[-1], a, b, answer[x & y]) for x, a in alice.items() for y, b in bob.items())
assert [k for k, *_ in boxes] == ["00", "01", "10", "11"]
s = SVG(470, 226)
for x, t in ((44, "box"), (190, "locked with"), (366, "inside")):
    s.text(x, 22, Plain(t), size=16, color="gray")
for r, (k, a, b, inside) in enumerate(boxes):
    y, mine = 36 + r * 46, (a, b) == held
    col = "blue" if mine else "#777777"
    s.text(44, y + 24, Plain(k), size=17, color=col)
    s.rect(84, y, 212, 36, stroke=col, fill="#dfe6ff" if mine else "#f4f4f4", sw=1.6 if mine else 1)
    s.text(190, y + 24, Plain(f"{a} and {b}"), size=17, color=col)
    s.rect(322, y, 88, 36, stroke=col, fill="#dfe6ff" if mine else "#f4f4f4", sw=1.6 if mine else 1)
    s.text(366, y + 24, Plain(inside), size=17, color=col)
s.save("img/gate.svg")
