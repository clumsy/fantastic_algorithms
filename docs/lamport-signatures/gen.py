"""Left: a signature on the first 8 of the 256 bits of a hash. Each bit has two secrets, for 0 and for 1, and the
signature shows the one that fits the bit (red). Right: the Merkle signature scheme, 8 one-time public keys as the leaves of a Merkle tree whose root is the
long-term public key; signing with key 5 also sends its 3 sibling hashes (blue)."""
import hashlib, sys
sys.path.insert(0, "../tools")
from svg import SVG

h = hashlib.sha256(b"pay bob 5").digest()
bits = [h[0] >> (7 - i) & 1 for i in range(8)]
s = SVG(560, 230)
for i, b in enumerate(bits):
    x = 74 + i * 25
    s.text(x + 10, 36, b, size=17, color="red")
    for v in (0, 1):
        rev = v == b
        s.rect(x, 56 + v * 44, 20, 34, stroke="red" if rev else "#999999", fill="#ffdede" if rev else "none", sw=1.8 if rev else 1)
for v, t in enumerate(("hash", "for 0", "for 1")): s.text(64, (36, 79, 123)[v], t, size=16, color="gray", anchor="end")
s.text(170, 172, "red: shown", size=16, color="red")
# the Merkle tree of 8 keys
X0, W = 330, 216
leaf = lambda j: X0 + j * W / 7
path = [5]
lv = [(leaf(j), 160) for j in range(8)]
levels = [lv]
while len(lv) > 1:
    lv = [((lv[i][0] + lv[i + 1][0]) / 2, lv[i][1] - 45) for i in range(0, len(lv), 2)]; levels.append(lv)
idx, sib = 5, []
for d in range(3): sib.append((d, idx ^ 1)); idx //= 2
pidx = [5 >> d for d in range(4)]
for d in range(3):
    for i, (x, y) in enumerate(levels[d]):
        px, py = levels[d + 1][i // 2]
        on = pidx[d] == i
        s.line(x, y - 8, px, py + 8, color="red" if on else "#999999", arrow=False, sw=2 if on else 1)
for d, lvl in enumerate(levels):
    for i, (x, y) in enumerate(lvl):
        col = "red" if pidx[min(d, 3)] == i else "blue" if (d, i) in sib else "black"
        s.circle(x, y, 8, stroke=col, fill="white", sw=2 if col != "black" else 1)
        if d == 0: s.text(x, y + 24, i, size=15, color=col)
s.text(levels[3][0][0], levels[3][0][1] - 14, "public", size=16, color="red")
s.text(X0 + W / 2, 214, "key 5 and its way up", size=16, color="gray")
s.save("img/schemes.svg")
