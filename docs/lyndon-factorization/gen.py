"""cut: banana and its endings under their own letters; an ending that comes before all above it is orange and cuts the word."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

WORD = "banana"
records, best = [], None
for i in range(len(WORD)):
    if best is None or WORD[i:] < best: best = WORD[i:]; records.append(i)
pieces = [WORD[a:b] for a, b in zip(records, records[1:] + [len(WORD)])]
assert pieces == ["b", "an", "an", "a"]
CW, X0, Y0, RH = 56, 40, 44, 32
s = SVG(X0 * 2 + 6 * CW, Y0 + 40 + 6 * RH + 12)
for a, b in zip(records, records[1:] + [len(WORD)]): s.rect(X0 + a * CW + 3, 8, (b - a) * CW - 6, 38, stroke="blue", fill="#dde6ff", sw=2)
for i, c in enumerate(WORD): s.text(X0 + i * CW + CW / 2, 35, Plain(c), size=23)
for r in records[1:]: s.line(X0 + r * CW, 2, X0 + r * CW, Y0 + 28 + r * RH, color="darkorange", dash=True, arrow=False, sw=2)
for i in range(len(WORD)):
    y = Y0 + 40 + i * RH; on = i in records
    for j in range(i, len(WORD)): s.text(X0 + j * CW + CW / 2, y + 7, Plain(WORD[j]), size=20, color="darkorange" if on else "gray")
s.save("img/cut.svg")
