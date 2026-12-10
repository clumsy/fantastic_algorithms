"""tokens: greedy LZ77 on "abracadabra, abracadabra!" and on "baaaaaaaa!", one box per byte; literals plain, copies
shaded with an arrow back to where they copy from and the (length, distance) pair. The second shows a copy that
overlaps its own source, distance 1, which repeats one byte like run-length coding."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

def greedy(s):
    out, i = [], 0
    while i < len(s):
        best = (0, 0)
        for j in range(i):
            k = 0
            while i + k < len(s) and s[j + k] == s[i + k]: k += 1
            if k > best[0]: best = (k, i - j)
        if best[0] >= 3: out.append((i, best[0], best[1])); i += best[0]
        else: out.append((i, 1, 0)); i += 1
    return out
C = 22
s = SVG(640, 270)
rows = [("abracadabra, abracadabra!", 30), ("baaaaaaaa!", 160)]
for text, y in rows:
    toks = greedy(text)
    for i, ch in enumerate(text):
        copy = next((t for t in toks if t[0] <= i < t[0] + t[1] and t[2]), None)
        s.rect(20 + i * C, y + 40, C - 2, 26, stroke="red" if copy else "#999999", fill="#ffdede" if copy else "none")
        s.text(20 + i * C + C / 2 - 1, y + 58, "␣" if ch == " " else ch, size=13)
    for (i, L, d) in toks:
        if not d: continue
        x1, x2 = 20 + i * C + C / 2, 20 + (i - d) * C + C / 2
        top = y + 38 - min(46, 14 + 2.6 * d)       # higher arcs for longer distances, so labels do not collide
        s.path(f"M{x1},{y + 38} C{x1},{top} {x2},{top} {x2},{y + 38}", color="red")
        s.text((x1 + x2) / 2, top - 3, f"({L}, {d})", size=11, color="red")
    lits = sum(1 for t in toks if not t[2]); cps = sum(1 for t in toks if t[2])
    s.text(20, y + 86, f"{len(text)} bytes → {lits} literals and {cps} cop{'y' if cps == 1 else 'ies'} (length, distance back): " + " ".join(text[t[0]] if not t[2] else f"({t[1]},{t[2]})" for t in toks), size=11, color="gray", anchor="start")
assert greedy("baaaaaaaa!")[2] == (2, 7, 1)
s.save("img/tokens.svg")
print(greedy(rows[0][0]))
