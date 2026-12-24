"""Gale-Shapley on three proposers and three acceptors: preference lists and the rounds of proposals."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex
P = {"A": ["y", "x", "z"], "B": ["x", "y", "z"], "C": ["x", "z", "y"]}
Q = {"x": ["A", "C", "B"], "y": ["B", "A", "C"], "z": ["A", "B", "C"]}
nxt = {p: 0 for p in P}; held = {}; free = ["A", "B", "C"]; log = []
while free:
    p = free.pop(0); a = P[p][nxt[p]]; nxt[p] += 1
    cur = held.get(a)
    if cur is None: held[a] = p; log.append((p, a, "accepted", None))
    elif Q[a].index(p) < Q[a].index(cur): held[a] = p; free.append(cur); log.append((p, a, "accepted", cur))
    else: free.append(p); log.append((p, a, "rejected", None))
s = SVG(600, 60 + 26 * max(len(log), 4))
s.text(10, 24, "proposers", anchor="start", size=13, color="gray")
for i, (p, l) in enumerate(P.items()): s.text(10, 50 + 24 * i, f"{p}:  {' > '.join(l)}", anchor="start", size=16)
s.text(140, 24, "acceptors", anchor="start", size=13, color="gray")
for i, (a, l) in enumerate(Q.items()): s.text(140, 50 + 24 * i, f"{a}:  {' > '.join(l)}", anchor="start", size=16)
s.text(275, 24, "proposals, in order", anchor="start", size=13, color="gray")
for i, (p, a, r, dumped) in enumerate(log):
    col = "blue" if r == "accepted" else "red"
    txt = f"{i + 1}. {p} → {a}: {r}" + (f", {a} drops {dumped}" if dumped else "")
    s.text(275, 50 + 24 * i, txt, anchor="start", size=16, color=col)
final = ", ".join(f"${p}$–${a}$" for a, p in sorted(held.items(), key=lambda t: t[1]))
s.text(10, 50 + 24 * 4, Tex(f"stable matching: {final}"), anchor="start", size=16)
s.save("img/rounds.svg")
print(log, held)
