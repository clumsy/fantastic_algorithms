"""Rabin-Karp on digits modulo 13 (the textbook example): window values, hits and a spurious hit."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

T, P, Q = "2359023141526739921", "31415", 13
m = len(P)
hp = int(P) % Q
vals = [int(T[s:s + m]) % Q for s in range(len(T) - m + 1)]
CW, X0 = 30, 60
s = SVG(X0 + CW * len(T) + 40, 190)
s.text(X0 - 10, 41, "text", anchor="end", italic=True)
for i, ch in enumerate(T):
    s.text(X0 + i * CW + CW / 2, 14, i, size=10, color="gray")
    s.rect(X0 + i * CW, 22, CW, CW)
    s.text(X0 + i * CW + CW / 2, 22 + CW / 2 + 5, ch)
s.text(X0 - 10, 96, "mod 13", anchor="end", size=12, italic=True)
for i, v in enumerate(vals):
    real = T[i:i + m] == P
    col = "blue" if real else ("red" if v == hp else "black")
    s.rect(X0 + i * CW, 76, CW, CW, stroke=col, sw=2 if v == hp else 1)
    s.text(X0 + i * CW + CW / 2, 76 + CW / 2 + 5, v, color=col)
hit = vals.index(hp); spur = [i for i, v in enumerate(vals) if v == hp and T[i:i + m] != P][0]
for i, col in [(hit, "blue"), (spur, "red")]:
    x1, x2 = X0 + i * CW + 3, X0 + (i + m) * CW - 3
    s.path(f"M{x1},{60} L{x1},{66} L{x2},{66} L{x2},{60}", color=col, arrow=False)
s.text(X0, 140, f"pattern {P} mod 13 = {hp}: windows with value {hp} are candidates", anchor="start", size=13)
s.text(X0, 162, f"blue: a real match at {hit}; red: a spurious hit at {spur} ({T[spur:spur + m]} mod 13 = {hp}), rejected by comparing characters", anchor="start", size=12, color="gray")
s.save("img/windows.svg")
print("hp", hp, "vals", vals, "hit", hit, "spurious", spur)
