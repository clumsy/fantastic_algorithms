"""switch: the bracelet BANANA read twice, with the favourite from bead 2 and the rival from bead 4, which wins at the fourth letter."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

S = "BANANA"
T = S + S
words = [T[k:k + 6] for k in range(6)]
assert min(words) == words[5] == "ABANAN" and words[2] == "NANABA"
W, X0 = 38, 100
s = SVG(X0 + W * len(T) + 6, 196)
for i, c in enumerate(T):
    s.text(X0 + (i + 0.5) * W, 18, Plain(str(i % 6 + 1)), size=16, color="gray")
    s.rect(X0 + i * W, 26, W, W, stroke="gray", fill="white" if i < 6 else "#eeeeee"); s.text(X0 + (i + 0.5) * W, 53, Plain(c), size=22)
for y, k, name in ((96, 1, "favourite"), (148, 3, "rival")):
    s.text(4, y + 26, Plain(name), size=19, anchor="start", color="blue" if name == "rival" else "black")
    for q in range(4):
        last = q == 3; win = name == "rival"
        s.rect(X0 + (k + q) * W, y, W, W, stroke="blue" if last and win else "black" if last else "gray", fill="#dde6ff" if not last else "white", sw=2.6 if last else 1)
        s.text(X0 + (k + q + 0.5) * W, y + 27, Plain(T[k + q]), size=22, color="blue" if last and win else "black")
s.save("img/switch.svg")
