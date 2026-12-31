"""spacetime: what Ann, Bob and Cem do, as dots on three lines with their three numbers, and the messages as arrows. Bob's
answer and Cem's question are red, because neither knew of the other."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

Y = {"Ann": 44, "Bob": 122, "Cem": 200}
ev = [("Ann", 90, None), ("Bob", 170, 0), ("Bob", 262, None), ("Cem", 130, None), ("Cem", 390, 2)]      # who, where, and whose message is read
who = list(Y); V = {w: [0, 0, 0] for w in who}; got = []
for w, x, m in ev:
    if m is not None: V[w] = [max(a, b) for a, b in zip(V[w], got[m])]
    V[w][who.index(w)] += 1; got.append(V[w][:])
assert got == [[1, 0, 0], [1, 1, 0], [1, 2, 0], [0, 0, 1], [1, 2, 2]]
s = SVG(480, 236)
for w, y in Y.items():
    s.text(8, y + 6, w, size=18, anchor="start"); s.line(56, y, 466, y, color="#999999", sw=1.3)
for (w, x, m) in ev:
    if m is not None:
        (u, x0, _) = ev[m]; y0, y1 = Y[u], Y[w]; L = ((x - x0) ** 2 + (y1 - y0) ** 2) ** 0.5; ux, uy = (x - x0) / L * 9, (y1 - y0) / L * 9
        s.line(x0 + ux, y0 + uy, x - ux, y1 - uy, color="blue", sw=1.8)
for k, ((w, x, m), v) in enumerate(zip(ev, got)):
    col = "red" if k in (2, 3) else "black"
    s.circle(x, Y[w], 7, fill=col, stroke=col)
    s.text(x, Y[w] - 14 if k not in (1, 4) else Y[w] + 28, Plain(", ".join(map(str, v))), size=17, color=col)
s.save("img/spacetime.svg")
