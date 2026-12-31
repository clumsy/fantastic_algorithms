"""split: Leo's flips. The first two choose the line on the note, and the rest up to the first 1 gives the number for it."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

MASK = 0xFFFFFFFF


def imul(a, b):
    return (a * b) & MASK


def hash32(s):
    """The same as hash32 in the demo: FNV-1a then the murmur3 finaliser."""
    h = 2166136261
    for ch in s.encode("utf-16-le")[::2]:  # ASCII words: one code unit each
        h ^= ch
        h = imul(h, 16777619)
    h ^= h >> 16; h = imul(h, 0x85EBCA6B)
    h ^= h >> 13; h = imul(h, 0xC2B2AE35)
    h ^= h >> 16
    return h


bits = lambda name: format(hash32(name), "032b")
note = {}
for name in "Ann Bob Cleo Dan Eve Finn Gina Hugo Ida Jack Kim Leo".split():
    line, rest = bits(name)[:2], bits(name)[2:]
    note[line] = max(note.get(line, 0), rest.index("1") + 1)
assert note == {"00": 4, "01": 2, "10": 2, "11": 2} and bits("Leo")[:8] == "00000101"
C, X0 = 40, 92
s = SVG(560, 268)
s.text(X0 - 14, 37, Plain("Leo"), size=21, anchor="end")
for i, b in enumerate(bits("Leo")[:10]):
    col = "blue" if i < 2 else "darkorange" if i < 6 else "#aaaaaa"
    s.rect(X0 + i * C, 10, C, C, stroke=col if i < 6 else "#cccccc", fill="#dde6ff" if i < 2 else "#ffe2d9" if i < 6 else "none", sw=1.6 if i < 6 else 1)
    s.text(X0 + i * C + C / 2, 37, Plain(b), size=20, color=col)
s.text(X0 + 10 * C + 12, 37, Plain("…"), size=20, color="#aaaaaa", anchor="start")
s.text(X0 + C, 76, Plain("which line?"), size=18, color="blue"); s.text(X0 + 4 * C, 76, Plain("first 1 at 4"), size=18, color="darkorange")
X, Y = 300, 104
for k, (line, v) in enumerate(sorted(note.items())):
    on = k == 0
    s.text(X - 14, Y + k * C + 27, Plain(line), size=20, color="blue" if on else "gray", anchor="end")
    s.rect(X, Y + k * C, 90, C, stroke="black", fill="#ffe2d9" if on else "none", sw=1.2)
    s.text(X + 45, Y + k * C + 27, Plain(str(v)), size=20, color="darkorange" if on else "black")
s.path(f"M{X0 + C},86 C{X0 + C},{Y + 36} {X0 + 2 * C},{Y + C / 2} {X - 44},{Y + C / 2}", color="blue", sw=1.8)
s.path(f"M{X0 + 4 * C + 56},70 C{X + 110},70 {X + 150},{Y + C / 2} {X + 96},{Y + C / 2}", color="darkorange", sw=1.8)
s.save("img/split.svg")
