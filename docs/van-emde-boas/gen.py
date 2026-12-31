"""decks: a hundred places on ten decks, five of them free, with the sign of each deck and the list of decks."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

FREE = [12, 15, 37, 38, 62]
decks = {}
for x in FREE: decks.setdefault(x // 10, []).append(x % 10)


def after(x):
    d, p = divmod(x, 10)
    if d in decks and max(decks[d]) > p: return d * 10 + min(q for q in decks[d] if q > p)
    e = min((e for e in decks if e > d), default=None); return None if e is None else e * 10 + min(decks[e])


assert [after(x) for x in (12, 15, 37, 38)] == FREE[1:] and list(decks) == [1, 3, 6]
CW, CH, X0, Y0 = 30, 24, 66, 34
s = SVG(X0 + 10 * CW + 122, Y0 + 10 * CH + 8)
s.text(X0 + 5 * CW, 18, Plain("place"), size=16, color="gray"); s.text(X0 - 14, 18, Plain("deck"), size=16, color="gray", anchor="end"); s.text(X0 + 10 * CW + 58, 18, Plain("sign"), size=16, color="gray")
for d in range(10):
    y = Y0 + d * CH; on = d in decks
    if on: s.rect(X0 - 38, y + 1, 26, CH - 2, stroke="darkorange", fill="#ffe2d9", sw=1.8)
    s.text(X0 - 25, y + 18, Plain(str(d)), size=17, color="darkorange" if on else "gray")
    for p in range(10):
        f = on and p in decks[d]; s.rect(X0 + p * CW, y, CW, CH, stroke="#999999", fill="#dde6ff" if f else "white")
        if f: s.text(X0 + p * CW + CW / 2, y + 18, Plain(str(p)), size=17, color="blue")
    if on: a, b = min(decks[d]), max(decks[d]); s.rect(X0 + 10 * CW + 12, y + 1, 96, CH - 2, stroke="darkorange", fill="white", sw=1.6); s.text(X0 + 10 * CW + 60, y + 17, Plain(f"{a} to {b}" if a < b else f"only {a}"), size=16)
s.save("img/decks.svg")
