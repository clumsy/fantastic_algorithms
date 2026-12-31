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
C = 24
s = SVG(640, 230)
rows = [("abracadabra, abracadabra!", 56), ("baaaaaaaa!", 152)]
for text, y in rows:
    toks = greedy(text)
    for i, ch in enumerate(text):
        copy = next((t for t in toks if t[0] <= i < t[0] + t[1] and t[2]), None)
        s.rect(20 + i * C, y + 40, C - 2, 28, stroke="red" if copy else "#999999", fill="#ffdede" if copy else "none")
        s.text(20 + i * C + C / 2 - 1, y + 60, "␣" if ch == " " else ch, size=18)
    for (i, L, d) in toks:
        if not d: continue
        x1, x2 = 20 + i * C + C / 2, 20 + (i - d) * C + C / 2
        h = 90 if d > 10 else 14 + 2.6 * d          # the long arc goes high above the label of the short one
        top = y + 38 - h
        s.path(f"M{x1},{y + 38} C{x1},{top} {x2},{top} {x2},{y + 38}", color="red")
        s.text((x1 + x2) / 2, y + 32 - 0.75 * h, f"{L} from {d} back", size=16, color="red")
assert greedy("baaaaaaaa!")[2] == (2, 7, 1)
s.save("img/tokens.svg")
print(greedy(rows[0][0]))
