import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

M = 16
CELL = 34
X0 = 30

# positions produced by the demo's hash for m = 16, k = 3
WORDS = {"dog": [7, 0, 9], "hen": [6, 13, 4], "rat": [15, 2, 5]}
QUERIES = {"owl": [10, 5, 0], "yak": [9, 4, 15]}
SET = sorted({p for ps in WORDS.values() for p in ps})


def cx(i):
    return X0 + i * CELL + CELL / 2


def bits(s, y, ones, highlight=(), hcolor="red"):
    for i in range(M):
        col = hcolor if i in highlight else "black"
        s.rect(X0 + i * CELL, y, CELL, CELL, stroke=col, sw=2 if i in highlight else 1)
        s.text(cx(i), y + CELL / 2 + 5, "1" if i in ones else "0", color=col if i in ones or i in highlight else "gray")
        s.text(cx(i), y + CELL + 14, i, size=11)


def words(s, items, y_word, y_bits, colors):
    n = len(items)
    for w_i, (w, ps) in enumerate(items):
        wx = X0 + (w_i + 0.5) * (M * CELL) / n
        col = colors[w_i]
        s.text(wx, y_word, w, size=16, color=col, italic=True)
        for p in ps:
            s.line(wx, y_word + 6, cx(p), y_bits - 2, color=col)


# empty
s = SVG(2 * X0 + M * CELL, 70)
bits(s, 10, set())
s.save("img/empty.svg")

# insertion
s = SVG(2 * X0 + M * CELL, 170)
words(s, list(WORDS.items()), 20, 100, ["black", "black", "black"])
bits(s, 100, set(SET))
s.save("img/insert.svg")

# queries
s = SVG(2 * X0 + M * CELL, 190)
s.text(X0 + M * CELL * 0.25, 20, "owl", size=16, italic=True)
s.text(X0 + M * CELL * 0.75, 20, "yak", size=16, italic=True, color="red")
for p in QUERIES["owl"]:
    s.line(X0 + M * CELL * 0.25, 26, cx(p), 98, color="blue" if p == 10 else "black", dash=p != 10)
for p in QUERIES["yak"]:
    s.line(X0 + M * CELL * 0.75, 26, cx(p), 98, color="red")
bits(s, 100, set(SET), highlight={10}, hcolor="blue")
s.text(X0, 175, "owl: bit 10 is 0, so definitely absent.", size=13, anchor="start", color="blue")
s.text(X0 + M * CELL, 175, "yak: bits 4, 9, 15 were set by others, a false positive.", size=13, anchor="end", color="red")
s.save("img/query.svg")

# false positive rate against k for m/n = 10
W, H, L, B = 520, 260, 60, 40
s = SVG(W, H)
ratio = 10
ks = list(range(1, 15))
fp = [(1 - math.exp(-k / ratio)) ** k for k in ks]
ymax = 0.12
px = lambda k: L + (k - 1) / (ks[-1] - 1) * (W - L - 20)
py = lambda v: H - B - v / ymax * (H - B - 20)
s.line(L, H - B, W - 10, H - B, arrow=False)
s.line(L, H - B, L, 10, arrow=False)
for k in ks:
    s.text(px(k), H - B + 18, k, size=12)
for v in [0, 0.04, 0.08, 0.12]:
    s.text(L - 8, py(v) + 4, f"{v:.2f}", size=12, anchor="end")
s.text((L + W) / 2, H - 6, "k (hash functions)", size=13, italic=True)
pts = " ".join(f"L{px(k)},{py(v)}" for k, v in zip(ks, fp))
s.path("M" + pts[1:], arrow=False)
for k, v in zip(ks, fp):
    s.circle(px(k), py(v), 3, fill="white")
kopt = ratio * math.log(2)
s.line(px(kopt), H - B, px(kopt), 20, color="red", dash=True, arrow=False)
s.text(px(kopt) + 6, 32, f"k = (m/n) ln 2 ≈ {kopt:.1f}", size=13, anchor="start", color="red")
s.text(W - 14, 60, "m/n = 10 bits per item", size=13, anchor="end")
s.save("img/fp.svg")
