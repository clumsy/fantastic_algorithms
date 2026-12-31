"""keys: the ten tickets of the post on lines from 0 to 1. The best ticket of each visitor is filled, the two winners are blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T = {"Ann": [0.62], "Bob": [0.35, 0.81], "Cleo": [0.12, 0.90, 0.44], "Dan": [0.71, 0.28, 0.55, 0.83]}
win = sorted(T, key=lambda v: max(T[v]))[-2:]
assert sorted(win) == ["Cleo", "Dan"]
s = SVG(560, 226)
X = lambda v: 80 + 400 * v
for i, (v, ts) in enumerate(T.items()):
    y = 28 + 46 * i; col = "blue" if v in win else "black"
    s.text(14, y + 7, Plain(v), size=20, color=col, anchor="start")
    s.line(X(0), y, X(1), y, color="gray", arrow=False, sw=1.2)
    for t in ts:
        on = t == max(ts); s.circle(X(t), y, 7.5 if on else 5.5, stroke=col if on else "gray", fill=col if on else "white", sw=1.6)
    s.text(X(1) + 14, y + 7, Plain(f"{max(ts):.2f}"), size=20, color=col, anchor="start")
for v, t in ((0, "0"), (1, "1")): s.text(X(v), 214, Plain(t), size=18, color="gray")
s.save("img/keys.svg")
